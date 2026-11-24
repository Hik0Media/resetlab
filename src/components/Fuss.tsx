import Link from "next/link";

export default function Fuss() {
  return (
    <footer>
      <div className="wrap">
        <Link className="logo" href="/">
          <img src="/img/logo.png" alt="" width={24} height={29} />
          <span>RESET LAB</span>
        </Link>
        <nav aria-label="Rechtliches">
          <Link href="/impressum/">Impressum</Link>
          <Link href="/datenschutz/">Datenschutz</Link>
          <a href="https://www.pinterest.de/resetlabhub/" rel="noopener">
            Pinterest
          </a>
        </nav>
        <span>© 2026 RESET LAB · Made by HS Media</span>
      </div>
    </footer>
  );
}
