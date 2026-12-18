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
   git clone [https://github.com/heiterandre-cpu/CLIckByDate.git](https://github.com/heiterandre-cpu/CLIckByDate.git)
   cd CLIckByDate
