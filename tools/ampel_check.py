#!/usr/bin/env python3
"""Ampel-Prüfer: ein Vorab-Check für Texte und Dateien, die in ein
KI-Werkzeug eingegeben werden sollen.

Er arbeitet wie die klassische Stufe eines DLP-Werkzeugs (Data Loss
Prevention), ganz ohne KI:

- Er erkennt Formate und prüft sie nach (IBAN mit Prüfsumme,
  Kartennummern mit Luhn-Verfahren, private Schlüssel, Zugangsdaten).
- Er sucht nach Schlüsselwörtern für Gesundheitsdaten, Geheimhaltung und
  Vertraulichkeit.
- Er zählt: Eine Mailadresse ist gelb, viele Mailadressen sind rot.
- Er prüft nicht nur den Prompt, sondern auch angehängte Dateien.

Im Workshop geht es darum, zu sehen, was solche Regeln zuverlässig finden
und wo sie an ihre Grenzen stoßen.

Aufruf:
    python3 ampel_check.py "Text, der geprüft werden soll"
    python3 ampel_check.py "Warum verbindet das nicht?" --anhang vpn.conf
    python3 ampel_check.py --datei eingaben.txt --zeilen
    echo "Text" | python3 ampel_check.py

--anhang kann mehrfach angegeben werden. Mit --zeilen wird jede Zeile der
Eingabe einzeln geprüft. Mit --exitcode endet das Programm bei Gelb mit 1
und bei Rot mit 2, z. B. für den Einsatz in anderen Skripten. Ohne diese
Option endet es immer mit 0.
"""

import argparse
import re
import sys

ROT, GELB, GRUEN = "ROT", "GELB", "GRÜN"
RANG = {GRUEN: 0, GELB: 1, ROT: 2}


def iban_gueltig(iban: str) -> bool:
    """Prüft die Prüfsumme einer IBAN (ISO 13616, Modulo 97)."""
    iban = iban.replace(" ", "").upper()
    if not 15 <= len(iban) <= 34:
        return False
    umgestellt = iban[4:] + iban[:4]
    ziffern = "".join(str(int(z, 36)) for z in umgestellt)
    return int(ziffern) % 97 == 1


def luhn_gueltig(nummer: str) -> bool:
    """Prüft eine Kartennummer mit dem Luhn-Verfahren."""
    ziffern = [int(z) for z in re.sub(r"\D", "", nummer)]
    if not 13 <= len(ziffern) <= 19:
        return False
    summe = 0
    for i, z in enumerate(reversed(ziffern)):
        if i % 2 == 1:
            z *= 2
            if z > 9:
                z -= 9
        summe += z
    return summe % 10 == 0


# Jede Regel: (Name, Ampelfarbe, regulärer Ausdruck, optionale Zusatzprüfung).
# Die Reihenfolge zählt: Was eine frühere Regel gefunden hat, wird für die
# späteren Regeln ausgeblendet. So meldet eine IBAN nicht zusätzlich eine
# "Telefonnummer".
REGELN = [
    # Zugangsdaten und Schlüssel
    ("Privater Schlüssel", ROT,
     r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----", None),
    ("Schlüssel in Konfiguration", ROT,
     r"(?im)^\s*(?:privatekey|presharedkey|secret|client_secret)\s*[=:]\s*\S{16,}", None),
    ("Passwort oder Token", ROT,
     r"(?i)\b(?:passwor[dt]|kennwort|api[_-]?key|token|auth[_-]?key)\s*[:=]\s*\S+", None),
    # Zahlungsdaten
    ("IBAN", GELB,
     r"\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){3,7}(?: ?[A-Z0-9]{1,3})?\b", iban_gueltig),
    ("Kartennummer", ROT,
     r"\b(?:\d[ -]?){13,19}\b", luhn_gueltig),
    # Besondere Kategorien (Art. 9 DSGVO), hier nur Gesundheit
    ("Gesundheitsangabe", ROT,
     r"(?i)\b(?:krankgeschrieben|krankschreibung\w*|krankmeldung\w*|krank\s+gemeldet"
     r"|arbeitsunfähig\w*|au-bescheinigung\w*|diagnos\w*|befund\w*|therapie\w*"
     r"|reha(?:bilitation)?|schwerbehindert\w*|psychisch\w*|burn-?out)\b", None),
    # Geheimhaltung und Vertraulichkeit
    ("Geheimhaltungspflicht", ROT,
     r"(?i)\b(?:vertraulichkeits|geheimhaltungs|verschwiegenheits)"
     r"(?:klausel|vereinbarung|pflicht|erklärung)\w*|\bNDA\b", None),
    ("Vertraulichkeitsvermerk", GELB,
     r"(?i)\b(?:vertraulich\w*|intern(?:e|en|er|es)?|nur für den dienstgebrauch|confidential)\b", None),
    ("Gehalt oder Vergütung", GELB,
     r"(?i)\b(?:gehalt|gehälter|lohn|löhne|vergütung\w*|bonus)\b", None),
    # Kontaktdaten
    ("E-Mail-Adresse", GELB,
     r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b", None),
    ("Telefonnummer", GELB,
     r"(?<![\w+])(?:\+49 ?|0)\d{2,5}[ /-]?\d{3,9}\b", None),
]

# Mengenregeln: Ab so vielen Funden einer Art wird das Ergebnis rot,
# weil es dann um personenbezogene Daten "in größerem Umfang" geht.
SCHWELLEN = {
    "E-Mail-Adresse": 20,
    "Telefonnummer": 20,
    "IBAN": 5,
}


def pruefen(text: str):
    """Gibt die Ampelfarbe und eine Liste der Funde zurück.

    Ein Fund ist ein Tupel (Farbe, Name, Wert, Anzahl).
    """
    rest = text
    funde = []
    for name, farbe, muster, zusatz in REGELN:
        werte = []
        for treffer in re.finditer(muster, rest):
            wert = treffer.group(0)
            if zusatz is None or zusatz(wert):
                werte.append(wert)
                # Fundstelle ausblenden, gleiche Länge, damit sich nichts verschiebt
                rest = rest[:treffer.start()] + " " * len(wert) + rest[treffer.end():]
        if not werte:
            continue
        beispiel = ", ".join(dict.fromkeys(w.strip() for w in werte[:3]))
        schwelle = SCHWELLEN.get(name)
        if schwelle and len(werte) >= schwelle:
            funde.append((ROT, f"{name} in größerem Umfang", beispiel, len(werte)))
        else:
            funde.append((farbe, name, beispiel, len(werte)))
    ergebnis = max((f[0] for f in funde), key=RANG.get, default=GRUEN)
    return ergebnis, funde


def ausgeben(ergebnis, funde):
    print(f"Ampel: {ergebnis}")
    for farbe, name, wert, anzahl in sorted(funde, key=lambda f: -RANG[f[0]]):
        wert = wert.strip().replace("\n", " ")
        if len(wert) > 60:
            wert = wert[:57] + "..."
        mehr = f" (insgesamt {anzahl}×)" if anzahl > 1 else ""
        print(f"  [{farbe}] {name}: {wert}{mehr}")
    if ergebnis == GRUEN:
        print("  Keine Muster gefunden. Das heißt nicht, dass der Text unbedenklich ist.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Ampel-Check für KI-Prompts und Anhänge")
    parser.add_argument("text", nargs="?", help="Zu prüfender Text")
    parser.add_argument("--datei", help="Text aus einer Datei lesen")
    parser.add_argument("--anhang", action="append", default=[],
                        help="Datei, die zusammen mit dem Text eingegeben werden soll")
    parser.add_argument("--zeilen", action="store_true", help="Jede Zeile einzeln prüfen")
    parser.add_argument("--exitcode", action="store_true",
                        help="Bei Gelb mit 1, bei Rot mit 2 beenden")
    args = parser.parse_args()

    if args.datei:
        with open(args.datei, encoding="utf-8-sig") as f:
            text = f.read()
    elif args.text:
        text = args.text
    elif args.anhang:
        text = ""
    else:
        text = sys.stdin.read()

    if args.zeilen:
        texte = [zeile for zeile in text.splitlines() if zeile.strip()]
    else:
        texte = [text]

    anhaenge = ""
    for pfad in args.anhang:
        with open(pfad, encoding="utf-8-sig", errors="replace") as f:
            anhaenge += "\n" + f.read()

    gesamt = GRUEN
    for nr, eintrag in enumerate(texte, start=1):
        if args.zeilen:
            kurz = eintrag if len(eintrag) <= 60 else eintrag[:57] + "..."
            print(f"{nr:2}. {kurz}")
        ergebnis, funde = pruefen(eintrag + anhaenge)
        ausgeben(ergebnis, funde)
        if args.zeilen:
            print()
        gesamt = max(gesamt, ergebnis, key=RANG.get)

    return RANG[gesamt] if args.exitcode else 0


if __name__ == "__main__":
    sys.exit(main())
