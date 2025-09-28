#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Quick YouTube to MP3 downloader
Fast download from YouTube
"""

import sys
from ytmp3_converter import YouTubeToMP3Converter

def quick_download():
    """Quick download function"""
    if len(sys.argv) < 2:
        print("❌ Please enter a YouTube URL!")
        print("Example: python3 quick_download.py https://www.youtube.com/watch?v=VIDEO_ID")
        return False
    
    url = sys.argv[1]
    print(f"🔗 Downloading from: {url}")
    print()
    
    # Create converter and download
    converter = YouTubeToMP3Converter()
    success = converter.download_audio(url)
    
    if success:
        print("\n🎉 Download completed!")
        converter.list_downloaded_files()
    
    return success

if __name__ == "__main__":
    quick_download()