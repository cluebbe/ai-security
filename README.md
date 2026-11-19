# Workshop: KI-Sicherheit, Datenschutz und Regulierung

Ein praxisnaher Workshop über drei Stunden zur Sicherheit von KI im
Unternehmen. Die Teilnehmenden zerlegen eine fehlerfreie KI-Phishing-Mail,
entwerfen eine Verifikationsregel gegen Deepfake-Anrufe, rechnen nach,
warum KI-Detektoren in Fehlalarmen ertrinken, und erleben Prompt Injection
an einem präparierten Angebot. Im zweiten Teil geht es um Schatten-KI und
eine Datenampel, eine KI-Richtlinie samt Halluzinationsprobe für
Rechtsquellen, eine DSGVO-Prüfung für KI in der Bewerberauswahl, die
Risikostufen der KI-Verordnung, die ersten 72 Stunden nach einem KI-Vorfall
und ein KI-Inventar als Kern eines Governance-Programms.

**Keine Programmierkenntnisse nötig.** Gearbeitet wird mit einem
KI-Chatbot, einem Texteditor und dem Browser. Ein optionaler Teil enthält
einen einfachen Ampel-Prüfer in Python.

Sprache des Workshops: Deutsch, weil es um die Anwendung von EU- und
deutschem Recht geht. Stand der Rechtslage: November 2026, einschließlich
der durch den Digital-Omnibus 2026 verschobenen Fristen der KI-Verordnung.

> Der Workshop ist kein Rechtsrat. Er hilft, die richtigen Fragen zu
> stellen, und ersetzt keine Prüfung durch Datenschutzbeauftragte oder
> Rechtsberatung.

---

## Erste Schritte

**Voraussetzungen:** ein kostenloses Konto bei einem KI-Chatbot (ChatGPT,
Claude, Gemini oder Microsoft Copilot), ein aktueller Browser, ein
Texteditor wie [Visual Studio Code](https://code.visualstudio.com). Für den
optionalen Teil Python 3.9 oder neuer.

Teilnehmende **brauchen dieses Repository nicht**. Sie legen einen eigenen
Ordner `ki-sicherheit` an und kopieren jede Materialdatei aus dem
Workshop-Text hinein, wie im Abschnitt *Vor dem Workshop* beschrieben. Die
Dateien hier sind die Referenzfassungen für Lehrende und zum Nachschlagen.

Arbeite die `.md`-Datei Abschnitt für Abschnitt durch: lesen, Aufgabe
selbst lösen, dann die Lösung aufklappen und vergleichen.

---

## Workshop

**Workshop:** [KI_SICHERHEIT_WORKSHOP.md](KI_SICHERHEIT_WORKSHOP.md)

**Materialdateien** (die Teilnehmenden legen sie in den Aufgaben selbst an):
[material/phishing_mail.txt](material/phishing_mail.txt) (Aufgabe 2) ·
[material/log_auszug.txt](material/log_auszug.txt) (Aufgabe 4) ·
[material/angebot_spedition.html](material/angebot_spedition.html) (Aufgabe 5, enthält absichtlich versteckten Text) ·
[material/unternehmensprofil.md](material/unternehmensprofil.md) (Aufgabe 7) ·
[material/richtlinie_vorlage.md](material/richtlinie_vorlage.md) (Aufgabe 7) ·
[material/dsfa_kurzvorlage.md](material/dsfa_kurzvorlage.md) (Aufgabe 8) ·
[material/ki_inventar.csv](material/ki_inventar.csv) (Aufgabe 11) ·
[tools/ampel_check.py](tools/ampel_check.py) (optionale Aufgabe 12, wird von GitHub heruntergeladen)

| Zeit | Teil |
|---|---|
| 0:00 – 0:10 | Einführung: drei Blickwinkel, Begriffe, Rahmenwerke, Zeitleiste der KI-Verordnung |
| 0:10 – 0:20 | Schlagzeilen einordnen: KI als Angriffswerkzeug, Verteidigungswerkzeug, Angriffsziel |
| 0:20 – 0:35 | Die perfekte Phishing-Mail: Warnzeichen jenseits der Rechtschreibung |
| 0:35 – 0:55 | Deepfake-Anrufe: Verifikationsregel und Checkliste für die erste Stunde |
| 0:55 – 1:15 | KI in der Verteidigung: Fehlalarme, ein Sprachmodell als Log-Analyst |
| 1:15 – 1:30 | Prompt Injection selbst erleben, OWASP Top 10 for LLM Applications |
| 1:30 – 1:40 | Pause |
| 1:40 – 1:55 | Schatten-KI, Privat- vs. Unternehmensangebot, die Datenampel |
| 1:55 – 2:10 | Eine KI-Richtlinie und die Halluzinationsprobe für Rechtsquellen |
| 2:10 – 2:25 | DSGVO-Prüfung: KI in der Bewerberauswahl, Art. 22, DSFA, Hochrisiko |
| 2:25 – 2:35 | Die Risikostufen der KI-Verordnung an zehn Fällen |
| 2:35 – 2:50 | Ein KI-Vorfall: die ersten 72 Stunden, Meldepflichten |
| 2:50 – 3:00 | KI-Inventar, Zuständigkeiten, Zwölf-Monats-Plan, Checkliste |
| Optional | Ein automatischer Ampel-Prüfer in Python und seine Grenzen |

Das Unternehmen in allen Beispielen, die *Nordwerk Logistik GmbH* in
*Musterstadt*, ist erfunden, ebenso alle Personen, Firmen, Domains
(`.example`) und Vorfälle. IP-Adressen stammen aus den für Dokumentation
reservierten Bereichen. Die IBAN im Phishing-Beispiel ist eine verbreitete
Beispiel-IBAN.
