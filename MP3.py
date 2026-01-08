import os
import yt_dlp
import subprocess
import sys
from pathlib import Path


def create_output_folder(output_path: str):
    """Create output folder if it doesn't exist."""
    os.makedirs(output_path, exist_ok=True)
    print(f"✓ Output folder ready: {output_path}\n")


def download_videos(urls: list, temp_folder: str):
    """Download videos from YouTube in mp4 format."""
    os.makedirs(temp_folder, exist_ok=True)

    ydl_opts = {
        "format": "best[ext=mp4]",  # Best quality mp4
        "outtmpl": os.path.join(temp_folder, "%(title).200B.%(ext)s"),
        "quiet": False,
        "noprogress": False,
    }

    print("=" * 60)
    print("DOWNLOADING VIDEOS FROM YOUTUBE")
    print("=" * 60)

    downloaded_files = []

    for url in urls:
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                print(f"\n➤ Downloading: {url}")
                info = ydl.extract_info(url, download=True)
                # Construct the full file path from the info
                title = info.get('title', 'Unknown')
                ext = info.get('ext', 'mp4')
                filename = os.path.join(temp_folder, f"{title}.{ext}")
                
                # Verify the file exists
                if os.path.exists(filename):
                    downloaded_files.append(filename)
                    print(f"✓ Downloaded: {title}")
                else:
                    # Try to find the file with any extension
                    base_path = os.path.join(temp_folder, title)
                    for file in os.listdir(temp_folder):
                        if file.startswith(title):
                            full_path = os.path.join(temp_folder, file)
                            downloaded_files.append(full_path)
                            print(f"✓ Downloaded: {title}")
                            break
        except Exception as e:
            print(f"✗ Error downloading {url}: {str(e)}")

    return downloaded_files


def convert_to_mp3(video_files: list, output_folder: str):
    """Convert mp4 videos to mp3 with best quality."""
    print("\n" + "=" * 60)
    print("CONVERTING TO MP3")
    print("=" * 60)

    for video_file in video_files:
        if not os.path.exists(video_file):
            print(f"✗ File not found: {video_file}")
            continue

        # Create mp3 filename
        mp3_filename = os.path.splitext(os.path.basename(video_file))[0] + ".mp3"
        output_path = os.path.join(output_folder, mp3_filename)

        try:
            print(f"\n➤ Converting: {os.path.basename(video_file)}")
            # Use ffmpeg for high-quality conversion
            command = [
                "ffmpeg",
                "-i", video_file,
                "-q:a", "0",  # Best quality (variable bit rate)
                "-map", "a",  # Extract only audio
                "-y",  # Overwrite output file
                output_path
            ]

            result = subprocess.run(command, capture_output=True, text=True)

            if result.returncode == 0:
                print(f"✓ Converted to MP3: {mp3_filename}")
                # Delete original mp4 file
                try:
                    os.remove(video_file)
                    print(f"  (Temporary mp4 file deleted)")
                except:
                    pass
            else:
                print(f"✗ Conversion failed: {result.stderr}")

        except Exception as e:
            print(f"✗ Error converting {video_file}: {str(e)}")


def main():
    """Main function to orchestrate the download and conversion process."""
    output_folder = "output"
    temp_folder = "temp_downloads"

    # Create output folder
    create_output_folder(output_folder)

    # Get user input for YouTube links
    print("=" * 60)
    print("YOUTUBE TO MP3 CONVERTER")
    print("=" * 60)
    print("\nEnter YouTube links separated by commas.")
    print("Example: https://www.youtube.com/watch?v=abc123, https://www.youtube.com/watch?v=def456\n")

    user_input = input("YouTube Links: ").strip()

    video_files = []

    if user_input:
        # Parse the URLs
        urls = [url.strip() for url in user_input.split(",")]
        urls = [url for url in urls if url]  # Remove empty strings

        if urls:
            print(f"\n✓ Found {len(urls)} link(s) to process")

            # Download videos
            video_files = download_videos(urls, temp_folder)

            if video_files:
                print(f"\n✓ Successfully downloaded {len(video_files)} video(s)")
    else:
        print("\n✓ No links provided, checking for existing videos...")

    # Check for any leftover videos in temp_downloads folder
    if os.path.exists(temp_folder):
        remaining_videos = [
            os.path.join(temp_folder, f) 
            for f in os.listdir(temp_folder) 
            if f.lower().endswith(('.mp4', '.mkv', '.webm', '.avi'))
        ]
        
        # Add any remaining videos not already in the list
        for video in remaining_videos:
            if video not in video_files:
                video_files.append(video)
        
        if remaining_videos and remaining_videos[0] not in video_files:
            print(f"\n✓ Found {len(remaining_videos)} existing video(s) in temp_downloads")

    if not video_files:
        print("\n✗ No videos found to convert. Exiting.")
        sys.exit(0)

    # Convert to MP3
    convert_to_mp3(video_files, output_folder)

    # Cleanup temp folder
    try:
        if os.path.exists(temp_folder) and not os.listdir(temp_folder):
            os.rmdir(temp_folder)
    except:
        pass

    print("\n" + "=" * 60)
    print("PROCESS COMPLETED!")
    print(f"MP3 files saved to: {os.path.abspath(output_folder)}")
    print("=" * 60)
    print("\nPress Enter to exit...")
    input()


if __name__ == "__main__":
    main()