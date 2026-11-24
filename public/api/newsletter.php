<?php
/**
 * RESET LAB – Newsletter-/Tracker-Anmeldung.
 *
 * Formular (Startseite, Themenseiten mit <Freebie>) -> diese Datei
 *   -> n8n-Webhook "RESET – Newsletter" (X-Webhook-Token)
 *   -> Brevo Double-Opt-in
 * Rückfallebene: Ist n8n nicht erreichbar, geht eine Mail per mail() an
 * fallback_mail; die Adresse wird dann von Hand in Brevo eingetragen
 * (ebenfalls mit Double-Opt-in).
 *
 * Konfiguration NUR aus <Domain-Root>/_private/config.php (außerhalb von
 * httpdocs, nie im Repository). Vorlage: _private/config.php.beispiel.
 *
 * Gespeichert wird hier nichts außer dem Rate-Limit-Zähler (HMAC der IP,
 * 1 Stunde). Ins Log kommen weder E-Mail-Adressen noch IP-Adressen.
 */

declare(strict_types=1);

header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');

const RL_LOG = 'RESET-Newsletter';
const RL_FREEBIES = ['52-wochen-tracker-2027'];
const RL_RATE_MAX = 5;          // Anmeldungen ...
const RL_RATE_WINDOW = 3600;    // ... pro IP und Stunde

// httpdocs/api/newsletter.php -> Domain-Root/_private/config.php
define('RL_CONFIG_FILE', dirname(__DIR__, 2) . '/_private/config.php');

// ---------------------------------------------------------------------------
// Hilfsfunktionen
// ---------------------------------------------------------------------------

function rl_log(string $nachricht): void
{
    // Landet im PHP-Fehlerlog des Abonnements (Plesk). Keine personenbezogenen Daten.
    error_log('[' . RL_LOG . '] ' . $nachricht);
}

function rl_weiter(string $pfad): never
{
    header('Location: ' . $pfad, true, 303);
    exit;
}

/** Schlichte Fehlerseite ohne Nutzereingaben im Ausgabetext. */
function rl_fehler(string $text, int $status): never
{
    http_response_code($status);
    header('Content-Type: text/html; charset=utf-8');
    $text = htmlspecialchars($text, ENT_QUOTES, 'UTF-8');
    echo <<<HTML
<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Anmeldung – RESET LAB</title>
<style>body{margin:0;background:#F2EDE8;color:#1A2B5F;font:18px/1.6 Inter,system-ui,sans-serif}
main{max-width:560px;margin:0 auto;padding:64px 24px}h1{font-weight:800;font-size:34px;line-height:1.1;letter-spacing:-.03em}
a{color:#1A2B5F;font-weight:700}</style></head>
<body><main><h1>Das hat nicht geklappt.</h1><p>{$text}</p><p><a href="/">Zurück zur Startseite</a></p></main></body></html>
HTML;
    exit;
}

/** POST-Feld als einzeiliger, bereinigter String. */
function rl_feld(string $name, int $max): string
{
    $wert = $_POST[$name] ?? '';
    if (!is_string($wert) || !mb_check_encoding($wert, 'UTF-8')) {
        return '';
    }
    $wert = preg_replace('/[\x00-\x1F\x7F]/', '', trim($wert)) ?? '';
    return mb_substr($wert, 0, $max);
}

/** Konfiguration laden. Fehlt sie, gibt es eine 503 – nie Beispielwerte. */
function rl_config(): array
{
    if (!is_file(RL_CONFIG_FILE) || !is_readable(RL_CONFIG_FILE)) {
        rl_log('config.php fehlt oder ist nicht lesbar: ' . RL_CONFIG_FILE);
        rl_fehler('Die Anmeldung ist gerade nicht verfügbar. Bitte versuch es später nochmal.', 503);
    }
    $config = require RL_CONFIG_FILE;
    if (!is_array($config)) {
        rl_log('config.php liefert kein Array.');
        rl_fehler('Die Anmeldung ist gerade nicht verfügbar. Bitte versuch es später nochmal.', 503);
    }
    return $config;
}

function rl_wert(array $config, string $schluessel): string
{
    return isset($config[$schluessel]) && is_string($config[$schluessel]) ? trim($config[$schluessel]) : '';
}

/**
 * Max. RL_RATE_MAX Anfragen pro IP in RL_RATE_WINDOW Sekunden.
 * Gespeichert wird nur ein HMAC der IP (Schlüssel = n8n-Token), keine Klartext-IP.
 * Ohne Token kein Zähler: Ein Schlüssel aus dem Repository wäre nicht geheim
 * (Datenschutzerklärung: "mit einem geheimen Schlüssel berechneter Prüfwert").
 * Ist der Speicher nicht nutzbar, wird nicht blockiert (lieber Anmeldung als Ausfall).
 */
function rl_rate_limit(array $config): void
{
    $ordner = rl_wert($config, 'rate_limit_dir');
    if ($ordner === '') {
        $ordner = rtrim(sys_get_temp_dir(), '/\\') . '/resetlab-ratelimit';
    }
    if (!@is_dir($ordner) && !@mkdir($ordner, 0700, true) && !@is_dir($ordner)) {
        rl_log('Rate-Limit-Ordner nicht anlegbar.');
        return;
    }

    $schluessel = rl_wert($config, 'n8n_token');
    if ($schluessel === '') {
        rl_log('Rate-Limit ohne Schlüssel übersprungen (n8n_token fehlt).');
        return;
    }
    $ip = (string) ($_SERVER['REMOTE_ADDR'] ?? 'unbekannt');
    $datei = $ordner . '/' . hash_hmac('sha256', $ip, $schluessel) . '.json';
    $jetzt = time();

    $h = @fopen($datei, 'c+');
    if ($h === false) {
        rl_log('Rate-Limit-Datei nicht öffnbar.');
        return;
    }
    flock($h, LOCK_EX);
    $alt = json_decode((string) stream_get_contents($h), true);
    $zeiten = array_values(array_filter(
        is_array($alt) ? $alt : [],
        static fn ($t): bool => is_int($t) && $t > $jetzt - RL_RATE_WINDOW
    ));
    $gesperrt = count($zeiten) >= RL_RATE_MAX;
    if (!$gesperrt) {
        $zeiten[] = $jetzt;
        ftruncate($h, 0);
        rewind($h);
        fwrite($h, (string) json_encode($zeiten));
        fflush($h);
    }
    flock($h, LOCK_UN);
    fclose($h);

    // Bei JEDEM Aufruf alle Zähler löschen, deren letzte Anmeldung älter als
    // eine Stunde ist (Datenschutzerklärung: nach einer Stunde beim nächsten
    // gültigen Absenden des Formulars gelöscht).
    foreach (glob($ordner . '/*.json') ?: [] as $f) {
        if ($f !== $datei && (int) @filemtime($f) < $jetzt - RL_RATE_WINDOW) {
            @unlink($f);
        }
    }

    if ($gesperrt) {
        rl_log('Rate-Limit erreicht.');
        header('Retry-After: ' . RL_RATE_WINDOW);
        rl_fehler('Zu viele Anmeldungen in kurzer Zeit. Bitte versuch es in einer Stunde nochmal.', 429);
    }
}

/** @return array{0: bool, 1: string} [ok, Notiz] */
function rl_an_n8n(array $config, array $daten): array
{
    $url = rl_wert($config, 'n8n_url');
    $token = rl_wert($config, 'n8n_token');
    if ($url === '' || $token === '') {
        return [false, 'n8n nicht konfiguriert'];
    }

    $curl = curl_init($url);
    curl_setopt_array($curl, [
        CURLOPT_POST => true,
        CURLOPT_POSTFIELDS => json_encode($daten, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES),
        CURLOPT_HTTPHEADER => ['Content-Type: application/json', 'X-Webhook-Token: ' . $token],
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_CONNECTTIMEOUT => 5,
        CURLOPT_TIMEOUT => 12,
    ]);
    $antwort = curl_exec($curl);
    $code = (int) curl_getinfo($curl, CURLINFO_HTTP_CODE);
    $fehler = curl_error($curl);
    unset($curl);

    if ($antwort !== false && $code >= 200 && $code < 300) {
        return [true, 'ok'];
    }
    $notiz = 'HTTP ' . $code . ($fehler !== '' ? ' / ' . $fehler : '');
    rl_log('n8n-Webhook fehlgeschlagen (' . $notiz . ')');
    return [false, $notiz];
}

function rl_rueckfall_mail(array $config, array $daten, string $notiz): bool
{
    $an = rl_wert($config, 'fallback_mail');
    $von = rl_wert($config, 'fallback_from');
    if (!filter_var($an, FILTER_VALIDATE_EMAIL)) {
        rl_log('Keine gültige fallback_mail konfiguriert.');
        return false;
    }

    $text = implode("\n", [
        'RESET LAB – Anmeldung NICHT automatisch eingetragen',
        '',
        'E-Mail:   ' . $daten['email'],
        'Freebie:  ' . $daten['freebie'],
        'Quelle:   ' . $daten['quelle'],
        'Eingang:  ' . $daten['angemeldet_am'],
        '',
        'Bitte in Brevo MIT Double-Opt-in eintragen (Liste "RESET LAB – Tracker 2027").',
        'Nicht direkt als bestätigt anlegen.',
        '',
        'Grund: n8n nicht erreichbar (' . $notiz . ')',
        '',
    ]);

    $kopf = ['MIME-Version: 1.0', 'Content-Type: text/plain; charset=utf-8', 'Content-Transfer-Encoding: 8bit'];
    $parameter = '';
    if (filter_var($von, FILTER_VALIDATE_EMAIL)) {
        $kopf[] = 'From: RESET LAB <' . $von . '>';
        $parameter = '-f' . $von; // Envelope-Sender zur Domain (SPF)
    }

    $betreff = mb_encode_mimeheader('RESET LAB: Anmeldung von Hand eintragen', 'UTF-8', 'B', "\r\n");
    $ok = $parameter !== ''
        ? mail($an, $betreff, $text, implode("\r\n", $kopf), $parameter)
        : mail($an, $betreff, $text, implode("\r\n", $kopf));
    if (!$ok) {
        rl_log('Rückfall-Mail fehlgeschlagen.');
    }
    return $ok;
}

// ---------------------------------------------------------------------------
// Ablauf
// ---------------------------------------------------------------------------

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST');
    rl_weiter('/');
}

$config = rl_config();

// Honigtopf: Bots füllen "website" aus. Still verwerfen, wie ein Erfolg aussehen lassen.
if (rl_feld('website', 100) !== '') {
    rl_log('Honigtopf ausgelöst.');
    rl_weiter('/danke/');
}

$email = rl_feld('email', 254);
if ($email === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    rl_fehler('Bitte gib eine gültige E-Mail-Adresse an.', 400);
}

$freebie = rl_feld('freebie', 60);
if (!in_array($freebie, RL_FREEBIES, true)) {
    $freebie = RL_FREEBIES[0];
}

$quelle = rl_feld('quelle', 100);
if (!preg_match('#^/[a-z0-9\-/]*$#', $quelle)) {
    $quelle = '/';
}

rl_rate_limit($config);

$daten = [
    'email' => $email,
    'freebie' => $freebie,
    'quelle' => $quelle,
    'angemeldet_am' => (new DateTimeImmutable('now', new DateTimeZone('Europe/Berlin')))->format(DATE_ATOM),
];

[$ok, $notiz] = rl_an_n8n($config, $daten);
if ($ok || rl_rueckfall_mail($config, $daten, $notiz)) {
    rl_weiter('/danke/');
}

rl_fehler('Die Anmeldung hat gerade nicht geklappt. Bitte versuch es gleich nochmal.', 502);
