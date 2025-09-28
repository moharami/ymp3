#!/bin/bash

echo "🎵 YouTube to MP3 Converter - Automatic Installation"
echo "=================================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3 first."
    exit 1
fi

echo "✅ Python 3 found"

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip3 first."
    exit 1
fi

echo "✅ pip3 found"

# Install Python requirements
echo "📦 Installing Python dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Python dependencies installed successfully"
else
    echo "❌ Error installing Python dependencies"
    exit 1
fi

# Check if FFmpeg is installed
if ! command -v ffmpeg &> /dev/null; then
    echo "⚠️  FFmpeg is not installed. It's required for MP3 conversion."
    echo "To install FFmpeg:"
    echo "  macOS: brew install ffmpeg"
    echo "  Ubuntu: sudo apt install ffmpeg"
    echo "  Windows: Download from ffmpeg.org"
else
    echo "✅ FFmpeg found"
fi

# Make the Python script executable
chmod +x ytmp3_converter.py
chmod +x quick_download.py

echo ""
echo "🎉 Installation completed!"
echo "To run the program: python3 ytmp3_converter.py"
echo "For quick download: python3 quick_download.py \"URL\""