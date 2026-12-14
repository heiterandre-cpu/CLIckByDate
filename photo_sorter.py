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

  #Schritt 2: Aufnahmedatum ermitteln (mit Fallback)

def get_photo_date(file: Path) -> str | None:
  ''' liefert datetime, datetimedigitized oder datetimeoriginal zurück falls vorhanden '''
  found_meta_data = []
  with Image.open(file) as img:
    exif_data = img.getexif() #lädt exif daten
    if not exif_data:
     pass
    if exif_data:
      ifd_tag = exif_data.get_ifd(ExifTags.IFD.Exif)
      date_time_original = ifd_tag.get(36867) #oder 0x9003 #liefert sub ifd tag
      print(type(exif_data))
      print(exif_data)
      print(date_time_original)
      found_meta_data.append(date_time_original)
    if ifd_tag:
      date_time_digitized = ifd_tag.get(36868) #liefert sub ifd tag
      found_meta_data.append(date_time_digitized)
    if ifd_tag:
      date_time = exif_data.get(306) #liefert ifd tag (nicht sub ifd tag)
      found_meta_data.append(date_time)
    else:
      datetime = dt.fromtimestamp(file.stat().st_mtime) #fallback falls kein exif vorhanden
      found_meta_data.append(date_time)
    for meta_data in found_meta_data:
      if meta_data is not None:
        return meta_data

#main

source_dir = input("Please enter the path to your source directory: ")

found_files = find_photo_files(source_dir, normalized_extensions)

for item in found_files:
  exif_date = get_photo_date(item)