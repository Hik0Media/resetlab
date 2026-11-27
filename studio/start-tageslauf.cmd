@echo off
REM RESET LAB Studio – startet Claude Code mit dem Tageslauf.
REM Einrichten: Verknüpfung zu dieser Datei in den Autostart-Ordner legen
REM (Win+R -> shell:startup) oder in der Aufgabenplanung "Bei Anmeldung" starten.
cd /d "E:\KI Business Zentrale\resetlab-redesign"
claude "/tageslauf"
