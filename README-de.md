## Python AIML-Chatbot

### Lokales Webinterface

Im Projektordner mit Python 3.10 ausführen. Die Installation ist nur einmal nötig.

```powershell
python -m pip install aiml==0.9.2
python webchat.py
```

Sobald die Adresse im Terminal erscheint, [Zenbot im Browser öffnen](http://127.0.0.1:8765/).
Mit **Enter** senden, mit **Umschalt + Enter** eine neue Zeile beginnen.
**Neuer Chat** startet ein separates Gespräch. Beim Neuladen verschwindet der sichtbare Verlauf.
Der Server hält den Gesprächskontext im Arbeitsspeicher und entfernt inaktive Sitzungen
nach einer Stunde bei der nächsten Anfrage. Mit **Strg + C** den Server beenden.

Der Webserver lädt die Regeln bei jedem Start aus der Dateiliste in `std-startup.aiml`.
Änderungen an AIML-Dateien werden nach einem Neustart wirksam. Fehlende Dateien werden
im Terminal gemeldet. Die Konsole aktualisiert ihren Cache `brain.dump` beim Start,
wenn die Startliste oder eine eingebundene AIML-Datei neuer ist.

### Zusatzregeln prüfen

`python -m unittest test_addon` prüft die Startliste, die Eingabebehandlung und die
Last-Fortress-Dateien anhand von `generation_summary.json`. Die 6.855 Kategorien
pro Datei sind XML-Einträge. Mehrfach vorkommende Fragen können sich beim Laden
überschreiben. Die Artikelzahl stammt aus dem ursprünglichen Wiki-Export.

Konsole und Webchat verwenden `safe_respond.py`. Die neuen Rechenregeln unterstützen
zwei ganze Operanden von 0 bis 10, etwa `3*4`, `Was ist 8 geteilt durch 3?` oder
`What is 7 minus 5?`. Nicht ganzzahlige Ergebnisse erscheinen als gekürzte Brüche.

Neu ist die Übersetzung der im Text als "aiml-en-us-foundation-alice" beschrieben Dateinen zu sozusagen "aiml-de-de-foundation-alice", sich daraus die Deutschesprache als fertig gestellte Übersetzung ergibt. 
Übersetzungsfehler bzw. Grammatikfehler sind möglich, wodurch es etwas missverständlich in dessen Antwort wirken k&ouml;nnte. 

Darüber hinaus habe ich ein Video im Verzeichnis _Video angefertigt, das den Chatbot etwas im Betrieb zeigen soll. 
![Video-Snapshot](_Video/snapshot.png)
 "Video-Snapshot des kurzen Videos." 
[Sehen Sie sich das kurze Video auf Youtube an](https://youtu.be/wrttUVYlzLw "Sehen Sie sich das kurze Video auf Youtube an").




Vor einer Weile schrieb ich ein kurzes Tutorial über das Erstellen eines AIML Chatbot und seine text-Ausgabe

via espeak (https://iniy.org/?p=68).


Nach Jahren stolperte ich über diesen Beitrag wieder und jetzt ist hier der zweite Teil, die Lasten der AI-Stiftung ist A. L. I. C. E.

AIML aus http://www.alicebot.org/aiml.html .


Um ehrlich zu sein, war ich ein wenig darüber überrascht, wie leicht diese zu finden sind und Dokumentation gibt es auf der

net, man diese einfachen aiml-Dateien ausführen. Es ist ein bisschen schwer zu finden, auf der Google Code-Seite:

https://code.google.com/archive/p/aiml-en-us-foundation-alice/


Aber diese AIMLs sind für die Pandorabots online-plattform optimiert, und ich wollte nur etwas spielen, um 

ein wenig mit diesem Zeug lokal vertraut zu sein.


Also hier ist ein Repository mit den aiml-Dateien im Lieferumfang enthalten:


- Basiert auf aiml-en-us-foundation-alice-1.9 zip-Datei von der AI Foundation-google code

- entfernte Pandorabots bestimmte Syntax

- Hinzugefügt std-startup.aiml mit den (meiner Meinung) richtigen laden der aiml-Dateien ermöglicht. 

- minimale Version eines Python Chatbot's. 


## Setup


Klonenen des git 
```bash
git clone https://github.com/dwhr-pi/python-aiml-chatbot.git
```

Erfordert Python3 ist (aber die Portierung des minimal-Skript zu python2 ist sehr einfach)
```bash
pip3 install python-aiml
```

Dann einfach im Terminal nachfolgend ausführen, um den Pfad zu dem Ordner der python-aiml-chatbot zu ändern:
```bash
cd python-aiml-chatbot
```


Und den Chatbot im Terminal starten mit:
```bash
./chatbot.py
```

Das Verzeichnis wieder entfernen mit: 
```bash
cd ~
rm -rf python-aiml-chatbot
```

## Wohin Sie von hier aus gehen.


Dieses minimal-Skript, nicht implementiert ist ein Präprozessor und aufgrund der Entfernung des Codes von einigen Pandorabots. 

Besondere Syntax, die es geben könnte einige merkwürdige Antworten, aber es ist ein Ausgangspunkt.


Fügen Sie Ihre eigenen AIML-Dateien auf der Unterseite der std-startup.aiml-Datei (so haben Sie höchste Priorität) mit ein. 

Und experimentieren damit, um die Herstellung des Bots etwas schlauer zu gestalten. 


Einschließlich der espeak-Ausgabe von meinem anderen blog-post, der auch Spaß machen könnte, (https://iniy.org/?p=68).


## Allgemeine Dokumentation (von der AI Foundation, google code)


Da hatte ich eine harte Zeit auf der Suche und nach dem laden, um die Informationen, die ich auch diese hier im repo veröffendliche. 



### Über die A. L. I. C. E. AIML-Dateien


Die aiml-en-us-foundation-alice enthalten eine Reihe von Kategorien mit doppelten Muster. Je nach AIML-interpreter verwendet, die Duplikate sind unterschiedlich gehand habt. 


Auf Pandorabots ist die Regel: Die Dateien werden in alphabetischer Reihenfolge der Dateien geladen, von Oben aus der Liste (unter dem "AIML-Dateien" Abschnitt) bis zu der Unterseite. Wenn eine Kategorie geladen wurde, die das gleiche Muster Pfad (d.h. gleicher input Muster, Muster und Thema-Muster- hat, erinnern Sie sich, dass &lt;that&gt; und &lt;topic&gt; eingestellt sind implizit), dann Pandorabots die frühere Kategorie verwirft und wählt die Antwort Vorlage aus dem zuletzt geladenen Kategorie aus.


Um ein Beispiel zu geben: Angenommen, eine Datei A.aiml hat eine category &lt;category&gt; &lt;pattern&gt;TEST&lt;/pattern&gt; &lt;template&gt;Das ist die Antwort von Datei-A.&lt;/template&gt; &lt;/category&gt; und eine Datei B.aiml hat eine category &lt;category&gt; &lt;pattern&gt;TEST&lt;/pattern&gt; &lt;template&gt;Das ist die Antwort von Datei B.&lt;/template&gt; &lt;/category&gt;


Vorausgesetzt, die Dateien wurden in alphabetischer Reihenfolge geladen, erst die A.aiml, bevor die B.aiml geladen wird. Dann ist die Antwort an des Eingang "Test" sollte dann "Dies ist die Antwort von Datei B." sein. 

A. L. I. C. E. AIML Datei-Bestellung


Die A. L. I. C. E. AIML-Dateien in aiml-en-us-foundation-alice geladen werden soll, in der folgenden Reihenfolge:


- Laden Sie zunächst die Sichere Reduktion Dateien reducation0.safe.aiml,...,reduction4.safe.aiml und reductuions.update.aiml.

- Zweitens, laden Sie die Mindpixel mp0-Dateien.aiml,...,mp6.aiml.

- Laden Sie dann alle verbleibenden AIML-Dateien.

- Pandorabots wird immer die Datei update.aiml als die Letzte Datei laden.


### AIML nutzt einem preprocessing-Schritt Normalisierung genannt.


Dieses AIML-Set ist entwickelt, um mit dem Standard-AIML Präprozessor-geliefert mit Pandorabots.com.


Der Präprozessor


Korrigiert einige Rechtschreibfehler und Redensarten (z.B. "wanna" --&gt; "wollen")

Ersatz Wörter für gemeinsame emoticons (z.B. ":-)" --&gt; "LÄCHELN")

Erweitert Kontraktionen (z.B. "nicht" --&gt; "nicht")

Entfernt intra-Satz Satzzeichen (z.B. "Dr. Wallace lebt auf St. John St. --&gt; "Dr Wallace lebt in der St. John St.")


Wir verweisen auf die obige substitutions Schritte als Normalisierung.


Der Letzte Schritt der Vorverarbeitung


Teilt Sätze basierend auf vordefinierten Zeichen ".", "!", ";" und "?"


Alle diese preprocessing-Schritte werden in der Konfigurationsdatei definiert. Neben der Konfigurationsdatei


Definiert Substitutionen für &lt;gender&gt;, &lt;person&gt; und &lt;person2-&gt;


Der Präprozessor normalisiert die Eingänge des Bots durch das laufen und durch eine Reihe von Substitutionen, dann teilt er sich den Eingang in den Sätzen und speist diese in den Bot.
