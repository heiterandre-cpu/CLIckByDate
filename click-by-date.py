from pathlib import Path
from PIL import ExifTags, Image
from datetime import datetime as dt
import shutil


EXTENSION_LIST = [".jpg", ".jpeg", ".JPG", ".CR2", ".cr2", ".png", ".gif"] #, ".nef", ".NEF"
normalized_extensions = [ext.lower() for ext in EXTENSION_LIST]

date_format = '%Y:%m:%d %H:%M:%S'

#mode=False
mode = input("\nPlease enter 'Test' for testing and 'Sort' for moving files:\n").lower()
while mode != "test" and mode != "sort":
  mode = input("\nWrong input!\nPlease enter 'Test' for testing and 'Sort' for moving files:\n").lower()
  
if mode == "test":
  dry_run_mode = True
  print("\n[****TEST-MODE activated! No files will be moved!****]")
elif mode == "sort":
  dry_run_mode = False
  print("[****SORT-MODE activated! Files will be sorted!****]")



#Schritt 1: Dateien finden & filtern

def find_photo_files(source_dir:str|Path, extensions:list) -> list:
  '''findet Dateien mit den Endungen aus der EXTENSION_LIST '''

  files = []

  source_dir = Path(source_dir).expanduser() #Löst das Home-Verzeichnis auf
  
  for entry in source_dir.rglob("*"): #geht den ordner samt Unterordner durch
    if not entry.is_relative_to(source_dir/"sorted_by_original_date"):
      if entry.is_file() and entry.suffix.lower() in extensions: #falls es eine datei ist und die Endung in EXTENSIONS_LIST existiert
        files.append(entry) #fügt gefundene dateien der liste files hinzu

  return sorted(files) # gibt alle gefundenen dateien als liste zurück

#Schritt 2: Aufnahmedatum ermitteln (mit Fallback)

def get_photo_date(file: Path)-> dt: 
  ''' liefert die Metadaten: datetime, datetimedigitized oder datetimeoriginal zurück falls vorhanden '''

  found_meta_data_dict = {} #dictionary

  with Image.open(file) as img:
    exif_data = img.getexif() #lädt exif daten
    ifd_tag = None

    if exif_data:
      ifd_tag = exif_data.get_ifd(ExifTags.IFD.Exif)
      date_time_original = ifd_tag.get(36867) #oder 0x9003 #liefert sub ifd tag
      found_meta_data_dict["date_time_original"] = date_time_original

    if ifd_tag is not None:
      date_time_digitized = ifd_tag.get(36868) #liefert sub ifd tag
      found_meta_data_dict["date_time_digitized"] = date_time_digitized

    if ifd_tag is not None:
      date_time = exif_data.get(306) #liefert ifd tag (nicht sub ifd tag)
      found_meta_data_dict["date_of_file_change"] = date_time
 
    meta_data_dict = {key: value for (key, value) in found_meta_data_dict.items() if value != None} #dictionary comprehension um zu sehen welche meta_data welche ist
    #print(meta_data_dict)

    for meta in meta_data_dict.values():
      if meta is not None:
        meta_cleaned = meta.strip("\x00").strip() #es werden Nullbytes (\x00) und whitespaces und zeilenumbrüche entfernt falls vorhanden

        try: #try except falls meta-data vorhanden aber leer oder zB. im falschen format hinterlegt ist
          meta_datetimeoriginal = dt.strptime(meta_cleaned, date_format)
          #print(meta_datetimeoriginal)
          return meta_datetimeoriginal
        except ValueError:
          continue
  
    date_time = dt.fromtimestamp(file.stat().st_mtime) #fallback falls kein exif vorhanden
    meta_data_dict["date_of_file_change"] = date_time
    #print(date_time)
    return date_time

# Schritt 3: Zielordner erstellen, bennen und Dateien hinverschieben

def create_folder_datetimeoriginal(source_dir: str|Path, found_files:list, dry_run:bool=False):
  
  
  #meta_name = get_photo_date(found_files[0])
  destination_dir = str(Path(source_dir).expanduser())
  path = Path(destination_dir + "/sorted_by_original_date")
  if not dry_run:
    path.mkdir(parents=True, exist_ok=True)
  return path

def move_files(created_folder:Path, found_files:list, dry_run:bool =False):  
  '''Verschiebt die gefundenen Dateien in den Zielordner (mit Namenskollisionslogik)'''
  if created_folder:                                    
    planned_destination_path = set()
    for file in found_files:                            
      date = get_photo_date(file)                       
      #print(file)
      source_path = file                                
      date = date.strftime("%Y-%m-%d")                  # Formatiert das Datum als Ordnernamen im Format JJJJ-MM-TT
      subfolder = Path(created_folder/date) 
      if not dry_run:            
        subfolder.mkdir(parents=True, exist_ok=True)
      elif dry_run:
        #print(f'**TEST_MODE** Will create: [{created_folder.name}]/[{subfolder.name}] in [{created_folder.parent.name}]')
        pass

      destination_path = Path(created_folder/date/file.name) 
 
      if destination_path.exists() or destination_path in planned_destination_path:                     # Prüft, ob am Zielort schon eine Datei mit diesem Namen liegt (Namenskollision)
        target_path = destination_path                  
        counter = 1                                     
        while target_path.exists() or target_path in planned_destination_path:                     # Wiederholt die Suche, solange der aktuelle Kandidatenpfad schon belegt ist
          target_path = destination_path.with_name(destination_path.stem + f"_{counter}" + destination_path.suffix) # Baut im selben Zielordner einen neuen Pfad mit angehängtem Zähler
          counter += 1
        if not dry_run:                                  
          shutil.move(source_path, target_path) #move
        elif dry_run:
          planned_destination_path.add(target_path)
          print(f'\n**TEST-MODE**: Collision-Alert: [{source_path.name}] -> [{created_folder.parent.name}/{created_folder.name}/{subfolder.name}/{target_path.name}]')         
      else:
        if not dry_run:
          shutil.move(source_path, destination_path) #move
        elif dry_run:
          planned_destination_path.add(destination_path)
          print(f'**TEST-MODE**: [{source_path.name}] -> [{created_folder.parent.name}/{created_folder.name}/{subfolder.name}/{destination_path.name}]')  





#main


source_dir = input("\nPlease enter the path to your source directory:\n")

found_files = find_photo_files(source_dir, normalized_extensions)

# for file in found_files:
#   date = get_photo_date(file)

created_folder = create_folder_datetimeoriginal(source_dir, found_files, dry_run=dry_run_mode)
move_files(created_folder, found_files, dry_run=dry_run_mode)
