// Hinweis zu Partnerlinks – steht im selben Abschnitt wie die Links.
// Wird nur gezeigt, wenn auf der Seite mindestens ein aktiver Partnerlink steht.
export default function Werbehinweis({ sichtbar = true }: { sichtbar?: boolean }) {
  if (!sichtbar) return null;
  return (
    <p className="werbung">
      * Partnerlink. Wenn du darüber ein Konto eröffnest, einen Vertrag abschließt oder etwas
      kaufst, erhält RESET LAB eine Provision. Für dich ändert sich am Preis nichts. Keine
      Anlageberatung.
    </p>
  );
}
