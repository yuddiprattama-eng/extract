import json
import os
import base64
from urllib.parse import urlparse

# Nama file HAR
HAR_FILE = "file.har"  # ganti sesuai nama file HAR kamu

# Folder output
OUTPUT_FOLDER = "extracted_files"
FOLDERS = {
    "html": os.path.join(OUTPUT_FOLDER, "html"),
    "css": os.path.join(OUTPUT_FOLDER, "css"),
    "js": os.path.join(OUTPUT_FOLDER, "js"),
    "images": os.path.join(OUTPUT_FOLDER, "images"),
    "fonts": os.path.join(OUTPUT_FOLDER, "fonts"),
    "other": os.path.join(OUTPUT_FOLDER, "other")
}

# Buat folder jika belum ada
for folder in FOLDERS.values():
    os.makedirs(folder, exist_ok=True)

# Map mimeType ke folder dan ekstensi
MIME_MAP = {
    "text/html": ("html", ".html"),
    "text/css": ("css", ".css"),
    "application/javascript": ("js", ".js"),
    "application/x-javascript": ("js", ".js"),
    "image/png": ("images", ".png"),
    "image/jpeg": ("images", ".jpg"),
    "image/jpg": ("images", ".jpg"),
    "image/webp": ("images", ".webp"),
    "image/gif": ("images", ".gif"),
    "font/woff2": ("fonts", ".woff2"),
    "font/woff": ("fonts", ".woff"),
    "application/font-woff": ("fonts", ".woff"),
}

# Load HAR file
with open(HAR_FILE, "r", encoding="utf-8") as f:
    har_data = json.load(f)

count = 0
for entry in har_data.get("log", {}).get("entries", []):
    request_url = entry["request"]["url"]
    content = entry["response"].get("content", {})
    text = content.get("text")
    if not text:
        continue

    mime = content.get("mimeType", "other")
    folder_name, ext = MIME_MAP.get(mime, ("other", ""))

    # Tentukan nama file dari URL
    path = urlparse(request_url).path
    filename = os.path.basename(path)
    if not filename:
        filename = f"file_{count}"
    if not filename.endswith(ext):
        filename += ext

    filepath = os.path.join(FOLDERS[folder_name], filename)

    # Simpan file (decode base64 kalau perlu)
    if content.get("encoding") == "base64":
        with open(filepath, "wb") as f:
            f.write(base64.b64decode(text))
    else:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(text)

    count += 1

print(f"✅ Selesai! {count} file berhasil diekstrak ke folder '{OUTPUT_FOLDER}'")
