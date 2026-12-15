from pathlib import Path
from PIL import ExifTags, Image
from datetime import datetime as dt

#Schritt 1: Dateien finden & filtern

EXTENSION_LIST = [".jpg", ".jpeg", ".JPG", ".CR2", ".cr2", ".png", ".gif"]
normalized_extensions = {ext.lower() for ext in EXTENSION_LIST}

date_format = '%Y:%m:%d %H:%M:%S'



def find_photo_files(source_dir:Path, extensions:list) -> list:
  '''findet Dateien mit den Endungen aus ser EXTENSION_LIST '''

  files = []

  source_dir = Path(source_dir).expanduser() #Löst das Home-Verzeichnis auf
  
  for entry in source_dir.rglob("*"): #geht den ordner samt Unterordner durch
    if entry.is_file() and entry.suffix.lower() in extensions: #falls es eine datei ist und die Endung in EXTENSIONS_LIST existiert
      files.append(entry) #fügt gefundene dateien der liste files hinzu

  return sorted(files) # gibt alle gefundenen dateien als liste zurück

  #Schritt 2: Aufnahmedatum ermitteln (mit Fallback)

def get_photo_date(file: Path) -> dt:
  ''' liefert datetime, datetimedigitized oder datetimeoriginal zurück falls vorhanden '''

  found_meta_data_dict = {} #dictionary

  with Image.open(file) as img:
    exif_data = img.getexif() #lädt exif daten
    ifd_tag = None

    if not exif_data:
     pass

    if exif_data:
      ifd_tag = exif_data.get_ifd(ExifTags.IFD.Exif)
      date_time_original = ifd_tag.get(36867) #oder 0x9003 #liefert sub ifd tag
      found_meta_data_dict["date_time_original"] = date_time_original

    if ifd_tag != None:
      date_time_digitized = ifd_tag.get(36868) #liefert sub ifd tag
      found_meta_data_dict["date_time_digitized"] = date_time_digitized

    if ifd_tag != None:
      date_time = exif_data.get(306) #liefert ifd tag (nicht sub ifd tag)
      found_meta_data_dict["date_of_file_change"] = date_time
 
    meta_data_dict = {key: value for (key, value) in found_meta_data_dict.items() if value != None} #dictionary comprehension um zu sehen welche meta_data welche ist
    #print(meta_data_dict)

    for meta in meta_data_dict.values():
      if meta is not None:
        meta_cleaned = meta.strip("\x00").strip() #es werden Nullbytes (\x00) und whitespaces und zeilenumbrüche entfernt falls vorhanden

        try: #try except falls meta-data vorhanden aber leer oder zB. im falschen format hinterlegt ist
          meta_datetimeoriginal = dt.strptime(meta_cleaned, date_format)
          print(meta_datetimeoriginal)
          return meta_datetimeoriginal
        except ValueError:
          date_time = dt.fromtimestamp(file.stat().st_mtime)
          return date_time
  
    else:
      date_time = dt.fromtimestamp(file.stat().st_mtime) #fallback falls kein exif vorhanden
      meta_data_dict["date_of_file_change"] = date_time
      print(date_time)
      return date_time

#main

source_dir = input("Please enter the path to your source directory: ")

found_files = find_photo_files(source_dir, normalized_extensions)

for file in found_files:
  get_photo_date(file)
  #print(type(get_photo_date(file)))
  

