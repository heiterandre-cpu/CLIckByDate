from pathlib import Path
from PIL import ExifTags, Image
from datetime import datetime as dt

#Schritt 1: Dateien finden & filtern

EXTENSION_LIST = [".jpg", ".jpeg", ".JPG", ".NEF", ".nef", ".CR2", ".cr2", ".png", ".gif"]
normalized_extensions = {ext.lower() for ext in EXTENSION_LIST}

files = []

def find_photo_files(source_dir:Path, extensions:list) -> list:
  '''findet Dateien mit den Endungen aus ser EXTENSION_LIST '''
  source_dir = Path(source_dir).expanduser() #Löst das Home-Verzeichnis auf
  #sorted_dir = sorted(source_dir)
  for entry in source_dir.rglob("*"): #geht den ordner samt Unterordner durch
    if entry.is_file() and entry.suffix.lower() in extensions: #falls es eine datei ist und die Endung in EXTENSIONS_LIST existiert
      files.append(entry) #fügt gefundene dateien der liste files hinzu

  return sorted(files) # gibt alle gefundenen dateien als liste zurück

  print(source_dir.resolve())
  print(source_dir.exists())
  print(source_dir)