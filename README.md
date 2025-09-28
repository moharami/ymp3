# YouTube to MP3 Converter

A simple and efficient program to convert YouTube videos to MP3 audio files.

## Features

- ✅ Download high-quality audio from YouTube videos
- 📁 Automatic saving to dedicated folder
- 🎵 Convert to MP3 format with 192kbps quality
- 🔍 YouTube URL validation
- 📋 Display list of downloaded files
- 🛡️ Error handling and user-friendly interface

## Installation and Setup

### 1. Install Python
Make sure Python 3.7 or higher is installed on your system.

### 2. Install FFmpeg
FFmpeg is required for converting files to MP3:

**macOS (with Homebrew):**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**Windows:**
Download from [FFmpeg official website](https://ffmpeg.org/download.html).

### 3. Install Python Dependencies
```bash
pip install -r requirements.txt
```

## Usage

### Running the Program
```bash
python3 ytmp3_converter.py
```

### Usage Example
1. Run the program
2. Enter the desired YouTube URL
3. Wait for the download to complete
4. The MP3 file will be saved in the `downloads` folder

### Quick Download
For direct downloads without interactive mode:
```bash
python3 quick_download.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Supported YouTube URL Formats:
- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`
- `https://www.youtube.com/embed/VIDEO_ID`
- `https://www.youtube.com/v/VIDEO_ID`

## Project Structure

```
ytmp3/
├── ytmp3_converter.py    # Main script
├── quick_download.py     # Quick download script
├── requirements.txt      # Dependencies
├── install.sh           # Installation script
├── README.md            # Usage guide
└── downloads/           # Downloaded files folder
```

## Example Output

```
🎵 YouTube to MP3 Converter
========================================

✅ Output directory ready: /Users/username/Projects/ytmp3/downloads

🔗 Enter YouTube URL (or 'exit' to quit):
URL: https://www.youtube.com/watch?v=dQw4w9WgXcQ

🔄 Downloading...
📹 Title: Rick Astley - Never Gonna Give You Up
⏱️  Duration: 03:32
✅ Download completed successfully!
📁 File saved to directory: /Users/username/Projects/ytmp3/downloads

📂 Downloaded files (1 files):
  1. Rick Astley - Never Gonna Give You Up.mp3 (8.2 MB)
```

## Troubleshooting

### "FFmpeg not found" Error
- Make sure FFmpeg is installed
- Add FFmpeg to your system PATH

### Download Errors
- Check your internet connection
- Verify the YouTube URL is valid
- The video might be restricted in your region

### Permission Errors
- Make sure you have write permissions in the download folder

## License

This project is released under the MIT License.

## Notice

Please use this tool only for downloading authorized content and respect copyright laws.