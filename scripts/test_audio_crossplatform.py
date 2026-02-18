import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from hardware_platform.detector import get_platform_module
from dotenv import load_dotenv

load_dotenv()

def test_audio_system():
    print("🎯 Testing Cross-Platform Audio System...")
    
    # Get platform-specific audio module
    platform_module = get_platform_module()
    audio = platform_module.audio
    
    # Show audio info
    audio.get_audio_info()
    
    # Test recording
    print("🎤 Testing recording (3 seconds)...")
    test_file = "audio_files/test_crossplatform.wav"
    os.makedirs("audio_files", exist_ok=True)
    
    if audio.record_audio(test_file, duration=3):
        print("✅ Recording successful")
        
        # Test playback
        print("🔊 Testing playback...")
        if audio.play_audio(test_file):
            print("✅ Playback successful")
        else:
            print("❌ Playback failed")
    else:
        print("❌ Recording failed")
    
    # Test TTS
    print("🗣️ Testing TTS...")
    if audio.text_to_speech("Cross platform audio test complete"):
        print("✅ TTS successful")
    else:
        print("❌ TTS failed")
    
    print("🎊 Cross-platform audio test finished!")

if __name__ == "__main__":
    test_audio_system()
