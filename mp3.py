import yt_dlp
from mutagen.easyid3 import EasyID3
from mutagen.id3 import ID3, APIC
import os
from PIL import Image
from version import __version__

print(f"yt-toolkit v{__version__} | KRV Labs")

URL = "https://www.youtube.com/watch?v=-LNuJRQfyVw"

BITRATE = "128"

TAGS = {
    "title": "Still Crazy For You (feat. Stephanie)",
    "artist": "Grandmaster Q",
    "album": "",
    "tracknumber": "1",
    "date": "2011",
    "genre": "Hardstyle"
}

ydl_opts = {
    "format": "bestaudio",
    "outtmpl": "%(title).200s.%(ext)s",
    "restrictfilenames": True,
    "ffmpeg_location": r"assets/ffmpeg-2026-04-30-git-cc3ca17127-essentials_build/bin",
    "cookiefile": "assets/cookies/cookies.txt",
    "js_runtimes": {
        "node": {
            "exe": r"C:\Program Files\nodejs\node.exe"
        }
    },
    "http_headers": {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
    },
    "postprocessors": [
        {
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": BITRATE,
        }
    ],
}

ORIGINAL_COVER = "assets/cover/z1.jpg"

PROCESSED_COVER = "assets/cover/z2.png"

def process_cover(input_path: str, output_path: str, size: int = 400) -> str:
    img = Image.open(input_path).convert("RGB")
    img = img.resize((size, size), Image.Resampling.LANCZOS)
    img.save(output_path, format="PNG", optimize=True)
    return output_path

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(URL, download=True)
    filename = ydl.prepare_filename(info)
    filename = os.path.splitext(filename)[0] + ".mp3"

audio = EasyID3(filename)

for key, value in TAGS.items():
    if value.strip():
        audio[key] = value

audio.save(v2_version=3)

if ORIGINAL_COVER:
    
    COVER = process_cover(ORIGINAL_COVER, PROCESSED_COVER)

    audio = ID3(filename)
    audio.delall("APIC")

    with open(COVER, "rb") as img:
        audio.add(APIC(
            encoding=3,
            mime="image/png",
            type=3,
            desc="Cover",
            data=img.read()
        ))

    audio.save(v2_version=3)

print(f"file downloaded: {filename}")