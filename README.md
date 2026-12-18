# CLIckByDate

Ein Python-Skript zum automatischen Sortieren von Fotos nach Aufnahmedatum in strukturierte Datumsordner (`YYYY-MM-DD`).

Das Skript liest die EXIF-Metadaten der Bilder aus, nutzt bei fehlenden oder ungültigen Metadaten einen Fallback auf das Änderungsdatum der Datei und schützt vor Überschreibungen bei Namenskollisionen.

## Features

- **Rekursive Dateisuche:** Durchsucht den angegebenen Quellordner inklusive Unterordnern nach unterstützten Bildformaten (`.jpg`, `.jpeg`, `.cr2`, `.png`, `.gif` – unabhängig von Groß-/Kleinschreibung).
- **Ausschluss des Zielordners:** Bereits sortierte Dateien im Ordner `sorted_by_original_date` werden bei erneuten Durchläufen ignoriert.
- **EXIF-Datumsermittlung mit Fallback:**
  1. `DateTimeOriginal` (EXIF-Tag `36867`)
  2. `DateTimeDigitized` (EXIF-Tag `36868`)
  3. `DateTime` (EXIF-Tag `306`)
  4. Fallback: Änderungsdatum der Datei (`stat().st_mtime`)
- **Namenskollisionsschutz:** Existiert am Zielort bereits eine Datei mit demselben Namen, wird automatisch ein Zähler angehängt (z. B. `IMG_0001_1.jpg`, `IMG_0001_2.jpg`).
- **Test-Modus (Dry Run):** Vor dem eigentlichen Verschieben lässt sich ein Probelauf starten, der keine Ordner anlegt und keine Dateien bewegt, aber alle geplanten Aktionen und Kollisionen in der Konsole anzeigt.

## Voraussetzungen

- Python 3.10+ (wegen `str | Path` Type Hints)
- [Pillow](https://pypi.org/project/Pillow/)

## Installation

1. Repository klonen:
   ```bash
   git clone https://github.com/heiterandre-cpu/CLIckByDate.git
   cd CLIckByDate
   ```

2. Virtuelle Umgebung erstellen und aktivieren:
   ```bash
   # Linux / macOS
   python3 -m venv .venv
   source .venv/bin/activate

   # Windows (PowerShell)
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Abhängigkeiten installieren:
   ```bash
   pip install Pillow
   ```

## Nutzung

Starte das Skript im Terminal:

```bash
python click-by-date.py
```

Anschließend wirst du interaktiv nach zwei Eingaben gefragt:
1. **Modus:**
   - `Test` – Dry-Run-Modus: Es werden keine Ordner erstellt und keine Dateien verschoben. Du siehst eine Vorschau inkl. Kollisionswarnungen.
   - `Sort` – Sortier-Modus: Erstellt `sorted_by_original_date/YYYY-MM-DD/` im Quellordner und verschiebt die Dateien dorthin.
2. **Pfad zum Quellordner:** z. B. `~/Bilder/Unsortiert` (Tilde `~` wird automatisch aufgelöst).

## Beispiel-Ordnerstruktur nach dem Sortieren

```text
<Quellordner>/
└── sorted_by_original_date/
    ├── 2023-02-02/
    │   └── IMG_20230202_190837.jpg
    └── 2026-06-18/
        ├── IMG_0001.jpg
        └── IMG_0001_1.jpg
```

## Geplante Verbesserungen

- Fehlerbehandlung für beschädigte oder nicht lesbare Bild-/RAW-Dateien
- Zusammenfassung am Ende des Laufs (Anzahl sortierter Dateien, Kollisionen, Fallbacks)
- CLI-Argumente über `argparse` (z. B. `--dry-run`)
- Optionale Trennung in Kernlogik und Benutzeroberfläche (`CLIckByDateUi`)
