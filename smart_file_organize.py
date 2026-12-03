
import os
import shutil

path = r"C:\Users\20488\OneDrive\Music"

file_names = os.listdir(path)

file_types = {
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".rtf"],
    "Spreadsheets": [".xls", ".xlsx", ".csv"],
    "Presentations": [".ppt", ".pptx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav", ".flac", ".aac"],
    "Compressed Files": [".zip", ".rar", ".7z", ".tar"],
    "Code Files": [".py", ".js", ".html", ".css", ".java", ".cpp", ".sql"],
    "Data Files": [".json", ".xml", ".yaml", ".db"],
    "Applications": [".exe", ".msi", ".apk"],
    "Fonts": [".ttf", ".otf", ".woff"]
}

for file in file_names:

    if not os.path.isfile(path + "\\" + file):
        continue

    extension = os.path.splitext(file)[1].lower()

    folder = "Other Files"

    for category, extensions in file_types.items():
        if extension in extensions:
            folder = category
            break

    if not os.path.exists(path + "\\" + folder):
        os.makedirs(path + "\\" + folder)

    shutil.move(path + "\\" + file, path + "\\" + folder + "\\" + file)

print("Files organized successfully!")
