from file_finder import FileFinder
from date_extractor import DateExtractor
from datetime import datetime as dt
from pathlib import Path

class PhotoSorter():
    def __init__(self, file_finder_object: FileFinder, date_extractor_object: DateExtractor, mode:str="move",dry_run:bool=False) -> None:
        self.destination_dir = Path(file_finder_object.destination_dir).expanduser()
        self.extractor = date_extractor_object
        self.mode = mode
        self.dry_run = dry_run

    def _resolve_target_path(self, file_path: Path, photo_date: dt):
        target_path = self.destination_dir/photo_date.strftime("%Y-%m-%d")/file_path.name
        candidate = target_path

        counter = 1
        while candidate.exists(): #falls es eine collsion mit einem existierendem pfad gibt, wird ein counter an den Dateinamen gehängt
            candidate = target_path.with_name(f"{file_path.stem}_{counter}{file_path.suffix}")
            counter +=1
        return candidate