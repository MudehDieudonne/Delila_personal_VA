import subprocess
import os

class AndroidAudio:
    @staticmethod
    def record_audio(filename, duration=4):
        """Record audio on Android using Termux"""
        try:
            # Start recording
            subprocess.run(["termux-microphone-record", "-f", filename, "-l", str(duration)], 
                         check=True, timeout=duration + 5)
            # Stop recording
            subprocess.run(["termux-microphone-record", "-q"], timeout=5)
            return True
        except subprocess.SubprocessError as e:
            print(f"Android recording failed: {e}")
            return False
    
    @staticmethod
    def play_audio(filename):
        """Play audio on Android"""
        try:
            subprocess.run(["termux-media-player", "play", filename], check=True, timeout=30)
            return True
        except subprocess.SubprocessError as e:
            print(f"Android playback failed: {e}")
            return False
    
    @staticmethod
    def text_to_speech(text):
        """TTS on Android"""
        try:
            subprocess.run(["termux-tts-speak", text], timeout=10)
            return True
        except subprocess.SubprocessError as e:
            print(f"Android TTS failed: {e}")
            return False

    @staticmethod
    def get_audio_info():
        """Get Android audio info"""
        print("📱 Android/Termux audio system")
        print("Note: Ensure Termux has microphone permissions")

# Create instance  
audio = AndroidAudio()
