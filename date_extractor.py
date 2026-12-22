from pathlib import Path
from PIL import ExifTags, Image
from datetime import datetime as dt

class DateExtractor():
    def __init__(self) -> None:
        self.date_format = '%Y:%m:%d %H:%M:%S'

    def extract_exif_data(self, file):
        found_meta_data_dict = {} #dictionary

        try:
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
                if meta is not None and type(meta) == str:
                  meta_cleaned = meta.strip("\x00").strip() #es werden Nullbytes (\x00) und whitespaces und zeilenumbrüche entfernt falls vorhanden
          
                  try: #try except falls meta-data vorhanden aber leer oder zB. im falschen format hinterlegt ist
                    meta_datetimeoriginal = dt.strptime(meta_cleaned, self.date_format)
                    #print(meta_datetimeoriginal)
                    return meta_datetimeoriginal
                  except ValueError:
                    continue
            
              date_time = dt.fromtimestamp(Path(file).stat().st_mtime) #fallback falls kein exif vorhanden
              meta_data_dict["date_of_file_change"] = date_time
              #print(date_time)
              return date_time
        except (OSError):
          date_time = dt.fromtimestamp(Path(file).stat().st_mtime) #fallback falls kein exif vorhanden
          meta_data_dict["date_of_file_change"] = date_time
          #print(date_time)
          try:
            return date_time
            except (OSError):
              return None
        