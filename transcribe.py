import subprocess
import os
import sys
import requests

def convert_to_wav(input_path, output_path="output_audio.wav"):
    """
    Converts any audio/video file to 16kHz mono WAV using ffmpeg.
    """
    try:
        command = [
            "ffmpeg", "-y",  # Overwrite if exists
            "-i", input_path,       # Input file
            "-ac", "1",             # Mono channel
            "-ar", "16000",         # 16kHz sampling rate
            output_path             # Output file
        ]
        subprocess.run(command, check=True)
        print(f"[✔] Converted to WAV: {output_path}")
        return output_path
    except subprocess.CalledProcessError as e:
        print(f"[✘] Error converting file: {e}")
        sys.exit(1)

def transcribe_audio(wav_file):
    """
    Sends WAV file to ASR endpoint and prints the result.
    """
    url = "https://vemana.swecha.org/transcribe/sync"
    with open(wav_file, 'rb') as f:
        files = {'file': f}
        response = requests.post(url, files=files)
        
    if response.status_code == 200:
        print("🔤 Transcribed Text:")
        print(response.text)
    else:
        print(f"❌ Failed. Status code: {response.status_code}")

if __name__ == "__main__":
    input_file = input("Enter path to audio/video file: ").strip()
    if not os.path.exists(input_file):
        print("❌ File does not exist.")
        sys.exit(1)

    wav_path = convert_to_wav(input_file)
    transcribe_audio(wav_path)
