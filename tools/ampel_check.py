#!/usr/bin/env python3
"""Ampel-Prüfer: ein sehr einfacher Vorab-Check für Texte, die in ein
KI-Werkzeug eingegeben werden sollen.

Er sucht nach Mustern, die auf personenbezogene oder vertrauliche Daten
hindeuten, und gibt eine Ampelfarbe aus. Er ist absichtlich einfach: Im
Workshop geht es darum, zu sehen, was solche Muster finden — und was nicht.

Aufruf:
    python3 ampel_check.py "Text, der geprüft werden soll"
    python3 ampel_check.py --datei prompt.txt
    echo "Text" | python3 ampel_check.py
"""

import argparse
import re
import sys

ROT, GELB, GRUEN = "ROT", "GELB", "GRÜN"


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


# (Name, Ampelfarbe, regulärer Ausdruck, optionale Zusatzprüfung)
REGELN = [
    ("IBAN", ROT, r"\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){3,7}(?: ?[A-Z0-9]{1,3})?\b", iban_gueltig),
    ("Kartennummer", ROT, r"\b(?:\d[ -]?){13,19}\b", luhn_gueltig),
    ("Passwort oder Schlüssel", ROT, r"(?i)\b(passwort|password|kennwort|api[_-]?key|secret|token)\s*[:=]\s*\S+", None),
    ("Gesundheitsangabe", ROT, r"(?i)\b(diagnose|krankschreibung|arbeitsunfähig|schwerbehinder\w*|therapie)\b", None),
    ("E-Mail-Adresse", GELB, r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b", None),
    ("Telefonnummer", GELB, r"(?<!\w)(?:\+49|0)\d{2,5}[ /-]?\d{3,9}\b", None),
    ("Vertraulichkeitsvermerk", GELB, r"(?i)\b(vertraulich|intern|nur für den dienstgebrauch|confidential)\b", None),
    ("Gehalt oder Vergütung", GELB, r"(?i)\b(gehalt|lohn|vergütung|bonus)\b", None),
]

RANG = {GRUEN: 0, GELB: 1, ROT: 2}


def pruefen(text: str):
    """Gibt die Ampelfarbe und eine Liste der Funde zurück."""
    funde = []
    for name, farbe, muster, zusatz in REGELN:
        for treffer in re.finditer(muster, text):
            wert = treffer.group(0)
            if zusatz is None or zusatz(wert):
                funde.append((farbe, name, wert))
    ergebnis = GRUEN
    for farbe, _, _ in funde:
        if RANG[farbe] > RANG[ergebnis]:
            ergebnis = farbe
    return ergebnis, funde


def main() -> int:
    parser = argparse.ArgumentParser(description="Einfacher Ampel-Check für KI-Prompts")
    parser.add_argument("text", nargs="?", help="Zu prüfender Text")
    parser.add_argument("--datei", help="Text aus einer Datei lesen")
    args = parser.parse_args()

    if args.datei:
        with open(args.datei, encoding="utf-8") as f:
            text = f.read()
    elif args.text:
        text = args.text
    else:
        text = sys.stdin.read()

    ergebnis, funde = pruefen(text)
    print(f"Ampel: {ergebnis}")
    for farbe, name, wert in funde:
        print(f"  [{farbe}] {name}: {wert}")
    if ergebnis == GRUEN:
        print("  Keine Muster gefunden. Das heißt nicht, dass der Text unbedenklich ist.")
    return {GRUEN: 0, GELB: 1, ROT: 2}[ergebnis]


if __name__ == "__main__":
    sys.exit(main())
