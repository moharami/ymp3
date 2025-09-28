#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YouTube to MP3 Converter
A program to convert YouTube videos to MP3 audio files
"""

import os
import sys
import yt_dlp
from pathlib import Path
import re


class YouTubeToMP3Converter:
    def __init__(self, output_dir="downloads"):
        """
        Initialize the converter
        
        Args:
            output_dir (str): Directory to save downloaded audio files
        """
        self.output_dir = Path(output_dir)
        self.create_output_directory()
    
    def create_output_directory(self):
        """Create output directory if it doesn't exist"""
        try:
            self.output_dir.mkdir(parents=True, exist_ok=True)
            print(f"✅ Output directory ready: {self.output_dir.absolute()}")
        except Exception as e:
            print(f"❌ Error creating directory: {e}")
            sys.exit(1)
    
    def sanitize_filename(self, filename):
        """
        Clean filename from invalid characters
        
        Args:
            filename (str): Original filename
            
        Returns:
            str: Sanitized filename
        """
        # Remove invalid characters for filename
        filename = re.sub(r'[<>:"/\\|?*]', '', filename)
        # Replace multiple spaces with single space
        filename = re.sub(r'\s+', ' ', filename)
        # Strip whitespace
        filename = filename.strip()
        return filename
    
    def is_valid_youtube_url(self, url):
        """
        Check if URL is a valid YouTube URL
        
        Args:
            url (str): URL to validate
            
        Returns:
            bool: True if valid YouTube URL
        """
        youtube_patterns = [
            r'(?:https?://)?(?:www\.)?youtube\.com/watch\?v=[\w-]+',
            r'(?:https?://)?(?:www\.)?youtu\.be/[\w-]+',
            r'(?:https?://)?(?:www\.)?youtube\.com/embed/[\w-]+',
            r'(?:https?://)?(?:www\.)?youtube\.com/v/[\w-]+'
        ]
        
        return any(re.match(pattern, url) for pattern in youtube_patterns)
    
    def download_audio(self, url):
        """
        Download audio from YouTube URL
        
        Args:
            url (str): YouTube URL
            
        Returns:
            bool: True if successful, False otherwise
        """
        if not self.is_valid_youtube_url(url):
            print("❌ Invalid YouTube URL!")
            return False
        
        # Configure yt-dlp options
        ydl_opts = {
            'format': 'bestaudio/best',
            'extractaudio': True,
            'audioformat': 'mp3',
            'outtmpl': str(self.output_dir / '%(title)s.%(ext)s'),
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'postprocessor_args': [
                '-ar', '44100'
            ],
            'prefer_ffmpeg': True,
            'keepvideo': False,
            # Add headers to bypass some restrictions
            'http_headers': {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            },
            # Try different extraction methods
            'extractor_args': {
                'youtube': {
                    'player_client': ['android', 'web'],
                    'skip': ['dash', 'hls']
                }
            }
        }
        
        try:
            print("🔄 Downloading...")
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # Get video info first
                info = ydl.extract_info(url, download=False)
                title = info.get('title', 'Unknown')
                duration = info.get('duration', 0)
                
                print(f"📹 Title: {title}")
                if duration:
                    minutes = duration // 60
                    seconds = duration % 60
                    print(f"⏱️  Duration: {minutes:02d}:{seconds:02d}")
                
                # Download the audio
                ydl.download([url])
                
                print("✅ Download completed successfully!")
                print(f"📁 File saved to directory: {self.output_dir.absolute()}")
                return True
                
        except yt_dlp.DownloadError as e:
            print(f"❌ Download error: {e}")
            return False
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            return False
    
    def list_downloaded_files(self):
        """List all downloaded MP3 files"""
        mp3_files = list(self.output_dir.glob("*.mp3"))
        
        if mp3_files:
            print(f"\n📂 Downloaded files ({len(mp3_files)} files):")
            for i, file in enumerate(mp3_files, 1):
                file_size = file.stat().st_size / (1024 * 1024)  # MB
                print(f"  {i}. {file.name} ({file_size:.1f} MB)")
        else:
            print("\n📂 No downloaded MP3 files found.")


def main():
    """Main function"""
    print("🎵 YouTube to MP3 Converter")
    print("=" * 40)
    
    # Create converter instance
    converter = YouTubeToMP3Converter()
    
    while True:
        print("\n🔗 Enter YouTube URL (or 'exit' to quit):")
        url = input("URL: ").strip()
        
        if url.lower() in ['exit', 'quit']:
            print("👋 Goodbye!")
            break
        
        if not url:
            print("❌ Please enter a valid URL.")
            continue
        
        # Download audio
        success = converter.download_audio(url)
        
        if success:
            converter.list_downloaded_files()
        
        print("\n" + "=" * 40)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Program stopped.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)