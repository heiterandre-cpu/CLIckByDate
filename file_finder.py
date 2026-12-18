from pathlib import Path

EXTENSION_SET = [".jpg",".png"]

class FileFinder():
    def __init__(self, source_dir, extensions=EXTENSION_SET) -> None:
        self.source_dir = Path(source_dir).expanduser()
        cleaned = ".".strip().lower()
        self.normalized_extension_set = set(
            "."+ext.lower().strip() 
            if not "." in ext and ext.strip().lower() and cleaned
            else ext.lower().strip() 
            for ext in extensions 
            )
        self.destination_dir = self.source_dir/"sorted_by_original_date" #Path(str(self.source_dir)+"/sorted_by_original_date")

    def add_extensions(self, extensions_to_add):
        if not "." in extensions_to_add:
            self.normalized_extension_set.add("."+extensions_to_add.lower().strip())
        else:
            self.normalized_extension_set.add(extensions_to_add.lower().strip())

    def remove_extensions(self, extensions_to_remove):
        if not "." in extensions_to_remove:
            self.normalized_extension_set.discard("."+extensions_to_remove.lower().strip())
        else:
            self.normalized_extension_set.discard(extensions_to_remove.lower().strip())

    def find_files(self):
        self.files = []
        if self.source_dir.resolve().exists() and self.source_dir.resolve().is_dir():
            for entry in self.source_dir.resolve().rglob("*"): #geht den ordner samt Unterordner durch
                if not entry.is_relative_to(self.destination_dir.resolve()):
                    if entry.is_file() and entry.suffix.lower() in self.normalized_extension_set: #falls es eine datei ist und die Endung in EXTENSIONS_LIST existiert
                        self.files.append(entry) #fügt gefundene dateien der liste files hinzu
        return sorted(self.files) # gibt alle gefundenen dateien als liste zurück
            
