from pathlib import Path

EXTENSION_SET = [".jpg",".png"]

class FileFinder():
    def __init__(self, source_dir, extensions=EXTENSION_SET) -> None:
        self.files = []
        self.source_dir = Path(source_dir).expanduser()
        self.normalized_extension_set = set(normalized for ext in extensions if (normalized := self.normalize_extension(ext)))
        self.destination_dir = self.source_dir/"sorted_by_original_date" #Path(str(self.source_dir)+"/sorted_by_original_date")

    def normalize_extension(self,ext):
        cleaned = ext.strip().lower()
        #print(cleaned)
        if not cleaned or cleaned.strip(".") == "" or cleaned.strip(".") == ".":
            return None
        if not cleaned.startswith("."):
            return f".{cleaned}"
        else:
            return cleaned

    def add_extensions(self, extensions_to_add):
        added_ext = extensions_to_add
        
        if isinstance(added_ext, (set, list, tuple)):
            for ext in added_ext:
                multi_input = self.normalize_extension(ext)
                if multi_input is not None:
                    self.normalized_extension_set.add(multi_input)
        elif isinstance(added_ext, str):
            single_input = self.normalize_extension(added_ext)
            if single_input is not None:
                self.normalized_extension_set.add(single_input)

    def remove_extensions(self, extensions_to_remove):
        removed_ext = extensions_to_remove
        if isinstance(removed_ext, (set, list, tuple)):
            for ext in removed_ext:
                multi_input = self.normalize_extension(ext)
                if multi_input is not None:
                    self.normalized_extension_set.discard(multi_input)
        elif isinstance(removed_ext, str):
            single_input = self.normalize_extension(removed_ext)
            if single_input is not None:
                self.normalized_extension_set.discard(single_input)

    def find_files(self):
        self.files = []
        resolved_source_path = self.source_dir.resolve()
        resolved_destination_path = self.destination_dir.resolve()
        if resolved_source_path.exists() and resolved_source_path.is_dir():
            for entry in resolved_source_path.rglob("*"): #geht den ordner samt Unterordner durch
                if not entry.is_relative_to(resolved_destination_path):
                    if entry.is_file() and entry.suffix.lower() in self.normalized_extension_set: #falls es eine datei ist und die Endung in EXTENSIONS_LIST existiert
                        self.files.append(entry) #fügt gefundene dateien der liste files hinzu
            self.files.sort()
        return self.files # gibt alle gefundenen dateien als liste zurück
            
