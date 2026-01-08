# YouTube to MP3 Downloader

A simple Python application that downloads videos from YouTube and converts them to high-quality MP3 files.

## Features

- ✓ Download multiple YouTube videos at once
- ✓ Convert videos to MP3 with best quality (variable bit rate)
- ✓ Automatic output folder creation
- ✓ Clean temporary file management
- ✓ Easy-to-use command-line interface
- ✓ Windows batch launcher included

## Requirements

Before using this tool, ensure you have the following installed:

1. **Python 3.7+** - Download from [python.org](https://www.python.org/)
2. **FFmpeg** - Download from [ffmpeg.org](https://ffmpeg.org/download.html)

### Quick Setup

The `launch.bat` file automatically handles Python package installation! It will:
- Create a virtual environment (venv) if it doesn't exist
- Install all required packages from `requirements.txt`
- Run the MP3 downloader

### Installing FFmpeg (Windows)

1. Download FFmpeg from https://ffmpeg.org/download.html
2. Extract the downloaded file
3. Add the FFmpeg `bin` folder to your system PATH:
   - Right-click "This PC" or "My Computer" → Properties
   - Click "Advanced system settings"
   - Click "Environment Variables"
   - Under "System variables", click "New"
   - Variable name: `PATH`
   - Variable value: `C:\path\to\ffmpeg\bin` (adjust path as needed)
   - Click OK and restart your terminal

To verify FFmpeg is installed correctly, run:
```bash
ffmpeg -version
```

### Manual Setup (Optional)

If you prefer to set up manually without using the batch file:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate.bat

# Install required packages
pip install -r requirements.txt

# Run the application
python MP3.py
```

## Usage

### Option 1: Using the Batch Launcher (Recommended)
Double-click `launch.bat` to start the application.

### Option 2: Using Command Prompt/PowerShell
Navigate to the folder and run:
```bash
python MP3.py
```

### Instructions

1. When prompted, enter one or more YouTube links separated by commas
2. Example:
   ```
   https://www.youtube.com/watch?v=dQw4w9WgXcQ, https://www.youtube.com/watch?v=jNQXAC9IVRw
   ```
3. Press Enter to start the download and conversion process
4. **Optional**: If you have videos already in the `temp_downloads` folder from a previous run, you can simply press Enter (without entering links) to convert those videos
5. The MP3 files will be saved in the `output` folder
6. Press Enter again to exit the application

## File Structure

```
MP3_Downloader/
├── MP3.py                 # Main Python script
├── launch.bat            # Windows batch launcher (handles venv setup)
├── requirements.txt      # Python package dependencies
├── README.md             # This file
├── venv/                 # Virtual environment (created automatically)
├── output/               # Output folder (created automatically)
└── temp_downloads/       # Temporary folder (cleaned up after conversion)
```

## Output Quality

The application uses the following settings for best quality:

- **Video Download**: Best available MP4 format
- **Audio Extraction**: Best quality variable bit rate (VBR) encoding
- **Format**: MP3 with -q:a 0 (highest quality)

## Troubleshooting

### FFmpeg not found
- Ensure FFmpeg is installed and added to your system PATH
- Restart your terminal after installing FFmpeg
- Verify with `ffmpeg -version`

### yt-dlp not found
- Run `pip install yt-dlp` to install the required package

### Video download fails
- Check that you have a stable internet connection
- Verify the YouTube URL is correct and the video is available
- Some videos may be restricted by geographic location or copyright

### Conversion fails
- Ensure FFmpeg is properly installed
- Check that you have sufficient disk space
- Try downloading the video manually to ensure it's accessible

## Notes

- Downloaded videos are temporarily stored and deleted after conversion
- The output folder is created automatically if it doesn't exist
- MP3 files are saved with the original video title
- Be mindful of copyright and only download content you have the right to download

## License

This tool is for personal use and educational purposes only. Users are responsible for respecting copyright and intellectual property rights.
