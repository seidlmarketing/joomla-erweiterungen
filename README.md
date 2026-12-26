# SEIDL Joomla-Erweiterungen

Komponenten und Module für **Joomla 6 / PHP 8.3+**. Version **6.0.0**.

## Komponenten

| Paket | Passendes Modul |
|---|---|
| [Immobilien](Komponenten/com_meinemanager-6.0.0.zip) | [Immobilien](Module/mod_seidl_immobilien-6.0.0.zip) |
| [Branchenbuch](Komponenten/com_seidlbranchenbuch-6.0.0.zip) | [Branchenbuch](Module/mod_seidl_branchenbuch-6.0.0.zip) |
| [Downloads](Komponenten/com_seidldownloads-6.0.0.zip) | [Downloads](Module/mod_seidl_downloads-6.0.0.zip) |
| [Hotel](Komponenten/com_seidlhotel-6.0.0.zip) | [Hotelübersicht](Module/mod_seidl_hoteluebersicht-6.0.0.zip) |
| [Referenzen](Komponenten/com_seidlreferenzen-6.0.0.zip) | [Referenzen](Module/mod_seidl_referenzen-6.0.0.zip) |
| [Stellenanzeigen](Komponenten/com_seidlstellen-6.0.0.zip) | [Stellen](Module/mod_seidl_stellen-6.0.0.zip) |

## Weitere Module

- [News](Module/mod_seidl_news-6.0.0.zip)
- [Multistep-Formular](Module/mod_seidl_multistepformular-6.0.0.zip) – benötigt für die Formularübermittlung eine passende RSForm-Installation und Formular-Konfiguration.

## Installation und Updates

1. Website und Datenbank sichern; zuerst auf einer Testwebsite installieren.
2. Die jeweilige ZIP unter Joomla → System → Installieren → Erweiterungen installieren. Zuerst die Komponente, danach ihr Modul. Vorhandene Erweiterungen **nicht deinstallieren**: deren Deinstallationsroutine löscht die zugehörigen Tabellen.
3. Diese erste Installation registriert automatisch die Updateadresse auf GitHub. Alte Pakete ohne Updateserver können diesen Schritt nicht automatisch entdecken.
4. Zukünftige Versionen erscheinen in Joomla unter System → Aktualisieren → Erweiterungen. Updates suchen und installieren. Die Freigabe erfolgt durch den Administrator.

Jede Erweiterung hat eine eigene XML im Ordner [Updates](Updates). Die Installationsdateien werden direkt von `raw.githubusercontent.com` ausgeliefert. Das Repository muss öffentlich erreichbar bleiben; Repositoryname, Branch `main` und Updatepfade müssen stabil bleiben. Die XML enthält eine SHA-256-Prüfsumme, Joomla-6-Einschränkung und PHP-Mindestversion.

## Quellcode und neue Versionen

Jede Installations-ZIP enthält den vollständigen Quellcode der jeweiligen Erweiterung. Zusätzlich enthält `quellcode-6.0.0.zip` die nach Komponenten/Modulen getrennten Quellen sowie `build.py` und Dokumentation.

Für ein neues Release das Quellcodearchiv in einen Arbeitsordner entpacken, Code und `<version>` der jeweiligen Manifestdatei ändern und `python3 build.py` ausführen. Neue ZIPs und `SHA256SUMS.txt` hochladen, anschließend die XML unter `Updates` aktualisieren. Bereits veröffentlichte Versions-ZIPs nicht überschreiben. Quellcodearchiv für jede neue Veröffentlichung erneuern.

## Änderungen in 6.0.0

- Joomla-6/PHP-8.3-Prüfung bei Installation und Update; GitHub-Updateserver integriert.
- Alte Modul-Klassenalias-Aufrufe ersetzt, MVCFactory-Schreibweise korrigiert, aktuelle Dokument-/Datenbankzugriffe verwendet.
- Verwaltungsansichten verwenden konkrete Modellmethoden statt des entfernten View-Zugriffs über `get()`.
- Berechtigungsprüfung für Kopieren, Statusänderungen und CSV-Export ergänzt.
- Frontend-Einzelabfragen beschränken sich auf veröffentlichte Datensätze.
- Hotel-Menülink korrigiert; Referenzen-Modul aus dem verschachtelten Stellen-Ordner in ein eigenständiges Paket übernommen.
- Stellen-Standardlayout korrigiert, leere Werte in HTML-Ausgaben behandelt, falsche Bildtitel-Feldnamen korrigiert.
- News-Template an die vorhandenen News-Felder angepasst; News 2/3 als Editorfelder korrigiert.

## Prüfung und Grenzen

Geprüft mit Joomla 6.2.2, PHP 8.5.7 und einer isolierten lokalen MariaDB: Installation und erneute Installation aller 14 Erweiterungen; Starten der sechs Komponenten einschließlich Verwaltungsmodelle und Formulare; Standardausgabe aller acht Module bei leerer Datenbank. PHP-Syntax und XML-/ZIP-Struktur geprüft.

Dies ersetzt keinen Abnahmetest mit bestehenden Kundendaten, individuellen Template-Overrides, allen Formularaktionen und Drittanbieter-Erweiterungen. Slider, Icons und Animationen können weiterhin vom Website-Template bereitgestellte Bibliotheken voraussetzen. RSForm-Übermittlung wurde nicht getestet. Vorhandene Copyright- und Lizenzangaben bleiben erhalten.

Die Quellen stammen ausschließlich aus den com_/mod_-Ordnern des Desktops einschließlich des darin enthaltenen Referenzen-Moduls. Der Desktop-Ordner „Elemente“ wurde nicht verwendet. Fremdprodukte wie AcyMailing und Linguise sind nicht Teil dieses Repositorys.
