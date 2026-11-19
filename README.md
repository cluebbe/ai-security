# Workshop: KI-Sicherheit, Datenschutz und Regulierung

Ein praxisnaher Workshop über dreieinhalb Stunden zur Sicherheit von KI im
Unternehmen, gedacht für Einsteiger ohne Vorkenntnisse. Die Teilnehmenden zerlegen eine fehlerfreie KI-Phishing-Mail,
entwerfen eine Verifikationsregel gegen Deepfake-Anrufe, rechnen nach,
warum KI-Detektoren in Fehlalarmen ertrinken, und erleben Prompt Injection
an einem präparierten Angebot. Im zweiten Teil geht es um Schatten-KI und
eine Datenampel, eine KI-Richtlinie samt Halluzinationsprobe für
Rechtsquellen, eine DSGVO-Prüfung für KI in der Bewerberauswahl, die
Risikostufen der KI-Verordnung, die ersten 72 Stunden nach einem KI-Vorfall
und ein KI-Inventar als Kern eines Governance-Programms.

**Keine Vorkenntnisse nötig**, weder in IT-Sicherheit noch in Datenschutz
oder Programmierung. Gearbeitet wird mit einem KI-Chatbot, einem
Texteditor und dem Browser. Ein Glossar am Ende erklärt alle Fachbegriffe. Ein optionaler Teil enthält
einen einfachen Ampel-Prüfer in Python.

Sprache des Workshops: Deutsch, weil es um die Anwendung von EU- und
deutschem Recht geht. Stand der Rechtslage: November 2026, einschließlich
der durch den Digital-Omnibus 2026 verschobenen Fristen der KI-Verordnung.

> Der Workshop ist kein Rechtsrat. Er hilft, die richtigen Fragen zu
> stellen, und ersetzt keine Prüfung durch Datenschutzbeauftragte oder
> Rechtsberatung.

---

## Erste Schritte

**Voraussetzungen:** kostenlose Konten bei zwei KI-Chatbots (z. B. ChatGPT,
Claude, Gemini oder Microsoft Copilot), ein aktueller Browser,
[Visual Studio Code](https://code.visualstudio.com). Für den
optionalen Teil Python 3.9 oder neuer.

Teilnehmende **brauchen dieses Repository nicht zu klonen**. Sie legen einen
eigenen Ordner `ki-sicherheit` an und kopieren jede Materialdatei aus dem
Workshop-Text hinein, wie im Abschnitt *Vor dem Workshop* beschrieben.
Zwei Dateien laden sie direkt von GitHub: das präparierte Angebot in
Aufgabe 5, damit sie den versteckten Text nicht vorher sehen, und das
Python-Skript in Aufgabe 12. Die
Dateien hier sind die Referenzfassungen für Lehrende und zum Nachschlagen.

Arbeite die `.md`-Datei Abschnitt für Abschnitt durch: lesen, Aufgabe
selbst lösen, dann die Lösung aufklappen und vergleichen.

---

## Workshop

**Workshop:** [KI_SICHERHEIT_WORKSHOP.md](KI_SICHERHEIT_WORKSHOP.md)

**Materialdateien** (die Teilnehmenden legen sie in den Aufgaben selbst an):
[material/unternehmensprofil.md](material/unternehmensprofil.md) (Einführung, in mehreren Aufgaben gebraucht) ·
[material/phishing_mail.txt](material/phishing_mail.txt) (Aufgabe 2) ·
[material/log_auszug.txt](material/log_auszug.txt) (Aufgabe 4) ·
[material/angebot_spedition.html](material/angebot_spedition.html) (Aufgabe 5, enthält absichtlich versteckten Text, wird heruntergeladen) ·
[material/richtlinie_vorlage.md](material/richtlinie_vorlage.md) (Aufgabe 7) ·
[material/dsfa_kurzvorlage.md](material/dsfa_kurzvorlage.md) (Aufgabe 8, Vertiefung) ·
[material/ki_inventar.csv](material/ki_inventar.csv) (Aufgabe 11) ·
[material/eingaben_aufgabe6.txt](material/eingaben_aufgabe6.txt) (Aufgabe 12, bei den Teilnehmenden `eingaben.txt`) ·
[tools/ampel_check.py](tools/ampel_check.py) (optionale Aufgabe 12, wird heruntergeladen)

| Zeit | Teil |
|---|---|
| 0:00 – 0:10 | Einführung (vorab gelesen): drei Blickwinkel, Begriffe, Rahmenwerke, Zeitleiste der KI-Verordnung |
| 0:10 – 0:20 | Schlagzeilen einordnen: KI als Angriffswerkzeug, Verteidigungswerkzeug, Angriffsziel |
| 0:20 – 0:35 | Die perfekte Phishing-Mail: Warnzeichen jenseits der Rechtschreibung |
| 0:35 – 0:55 | Deepfake-Anrufe: Verifikationsregel und Sofortmaßnahmen nach einer Fehlüberweisung |
| 0:55 – 1:15 | KI in der Verteidigung: Fehlalarme, ein Sprachmodell als Log-Analyst |
| 1:15 – 1:30 | Prompt Injection selbst erleben, OWASP Top 10 for LLM Applications |
| 1:30 – 1:40 | Pause |
| 1:40 – 2:00 | Schatten-KI, Privat- vs. Unternehmensangebot, die Datenampel |
| 2:00 – 2:20 | Eine KI-Richtlinie und die Halluzinationsprobe für Rechtsquellen |
| 2:20 – 2:40 | DSGVO-Prüfung: KI in der Bewerberauswahl in sechs Kernfragen |
| 2:40 – 2:55 | Die Risikostufen der KI-Verordnung an zehn Fällen |
| 2:55 – 3:10 | Ein KI-Vorfall: die ersten 72 Stunden, Meldepflichten nach Rolle |
| 3:10 – 3:25 | KI-Inventar, Zuständigkeiten, Zwölf-Monats-Plan |
| 3:25 – 3:30 | Abschluss: Fragen und Checkliste |
| Optional | Ein automatischer Ampel-Prüfer in Python und seine Grenzen |

Das Unternehmen in allen Beispielen, die *Nordwerk Logistik GmbH* in
*Musterstadt*, ist erfunden, ebenso alle Personen, Firmen, Domains
(`.example`) und Vorfälle. IP-Adressen stammen aus den für Dokumentation
reservierten Bereichen. Die IBAN im Phishing-Beispiel ist eine verbreitete
Beispiel-IBAN.
