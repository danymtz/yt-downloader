# YouTube Downloader video to MP3

Python script to download audio from youtube; this program converts MP3 and adds personalized metadata.

---

## Requirements

### 1. Python

* Python 3.10

Verify version:

```bash
python --version
```

---

### 2. FFmpeg

Download from:
https://www.gyan.dev/ffmpeg/builds/

Save on assets

Script example use:

```python
"ffmpeg_location": r"assets/ffmpeg-xxxx/bin"
```

---

### 3. Node.js (optional but recommended)

Download from:
https://nodejs.org/

Verify version:

```bash
node -v
```

---

### 4. Python Dependencies

Install:

```bash
python -m pip install -U yt-dlp
python -m pip install mutagen
python -m pip install pillow
```

---

## Project structure

```
project/
│
├── mp3.py
├── assets/
│   ├── cover/
│   │   └── z2.png
│   ├── cookies/
│   │   └── cookies.txt (optional)
│   └── ffmpeg-xxxx/
│       └── bin/
```

---

## Configuration

### Video Url

```python
URL = "https://www.youtube.com/watch?v=..."
```

---

### Audio bitrate
#### Recommended options:  "96", "128", "192", "256", "320"

```python
BITRATE = "128"
```

---

### Cover image

```python
COVER = "assets/cover/z2.png"
```

---

### Tags (metadata)

```python
TAGS = {
    "title": "Song title",
    "artist": "Artist Name",
    "album": "album name",
    "tracknumber": "1",
    "date": "2024",
    "genre": "Pop"
}
```

Supported fields:

* title
* artist
* album
* tracknumber
* date
* genre

---

### Cookies (optional)

Necessary if YouTube blocks access:

```python
"cookiefile": "assets/cookies/cookies.txt"
```

---

## Use

Execute:

```bash
python mp3.py
```

Output:

```
file downloaded: file_name.mp3
```

---

## What does this script do?

1. Download the best available audio with `yt-dlp`
2. Converts to MP3 using FFmpeg
3. Apply metadata (ID3 tags)
4. Set album cover

---

## Important notes

### Cookies

* It may expire
* Not necessary
* Use en case "Sign in" error

---

### Node.js warning

If you see:

```
No supported JavaScript runtime...
```

It's no critical.
The script will run in the most cases.

---

## License

Personal use / education.
We respect YouTube terms.

---
