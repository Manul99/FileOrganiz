import os
import shutil
from pathlib import Path

downloadsFolder = Path.home() / "Downloads"

OraganizedFolder = downloadsFolder / "Organized"

file_types = {
    "Images":[".jpg",".png",".jpeg"],
    "Documents":["pdf","txt","docx"]
}


for folder in list(file_types.keys()) + ["Others"]:
    path = OraganizedFolder / folder
    path.mkdir(parents=True, exist_ok=True)

def moveFiles():
    for filePath in downloadsFolder.iterdir():
        if filePath.is_dir():
            if filePath.name == "Organized":
                continue
            else:
                continue

        fileExt = filePath.suffix.lower()
        moved = False

        for folder, extensions in file_types.items():
            if fileExt in extensions:
                shutil.move(str(filePath),str(OraganizedFolder / folder / filePath.name))
                moved = True
                break

        if not moved:
            shutil.move(str(filePath), str(OraganizedFolder / "Others" / filePath.name))

if __name__ == "__main__":
    moveFiles()
    print("Download folder organized succesfully!")