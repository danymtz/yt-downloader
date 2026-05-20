# Imporatnte tener instalado FFmpeg desde: https://www.gyan.dev/ffmpeg/builds/

# Para actualzar el ytdlp ---- python -m pip install -U yt-dlp
# python -m pip install mutagen

import yt_dlp
from mutagen.easyid3 import EasyID3
from mutagen.id3 import ID3, APIC
import os

URL = "https://www.youtube.com/watch?v=x_c--I2PSPc"
BITRATE = "128"

COVER = "assets/cover/z2.png"

TAGS = {
    "title": "Quizá, Quizá, Quizá",
    "artist": "Rigo Tovar",
    "album": "Cómo Será La Mujer",
    "tracknumber": "5",
    "date": "1973",
    "genre": "Cumbia"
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

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    #ydl.download([URL])
    info = ydl.extract_info(URL, download=True)
    filename = ydl.prepare_filename(info)
    filename = os.path.splitext(filename)[0] + ".mp3"

audio = EasyID3(filename)

for key, value in TAGS.items():
    if value.strip():
        audio[key] = value

audio.save(v2_version=3)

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