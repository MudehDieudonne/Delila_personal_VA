import subprocess
import os
import tempfile

class LinuxAudio:
    @staticmethod
    def record_audio(filename, duration=4):
        """Record audio on Linux"""
        try:
            # Try using arecord (ALSA)
            result = subprocess.run([
                "arecord", 
                "--format", "S16_LE", 
                "--rate", "16000", 
                "--channels", "1",
                "--duration", str(duration), 
                filename
            ], capture_output=True, text=True, timeout=duration + 5)
            
            if result.returncode == 0:
                return True
            else:
                print(f"arecord failed: {result.stderr}")
                return False
                
        except (subprocess.SubprocessError, FileNotFoundError) as e:
            print(f"Linux recording failed: {e}")
            return False
    
    @staticmethod
    def play_audio(filename):
        """Play audio on Linux"""
        try:
            subprocess.run(["aplay", filename], check=True, timeout=30)
            return True
        except (subprocess.SubprocessError, FileNotFoundError) as e:
            print(f"Linux playback failed: {e}")
            return False
    
    @staticmethod
    def text_to_speech(text):
        """TTS on Linux - Neural Voice Priority"""
        try:
            # PRIORITY 1: Piper TTS (Natural Neural Voice)
            try:
                from hardware_platform.piper_tts import PiperTTS
                piper = PiperTTS()
                if piper.available:
                    success = piper.speak(text)
                    if success:
                        return True
                    print("⚠️  Piper TTS failed, trying fallback...")
            except Exception as e:
                print(f"⚠️  Piper TTS error: {e}, trying fallback...")
            
            # FALLBACK 1: spd-say with feminine parameters
            try:
                subprocess.run(
                    ["spd-say", "-t", "female1", "-p", "20", "-r", "-10", text],
                    timeout=10,
                    check=True
                )
                return True
            except (subprocess.SubprocessError, FileNotFoundError):
                pass
            
            # FALLBACK 2: Basic spd-say
            try:
                subprocess.run(["spd-say", text], timeout=10, check=True)
                return True
            except (subprocess.SubprocessError, FileNotFoundError):
                pass
            
            # FALLBACK 3: espeak (last resort)
            try:
                subprocess.run(
                    ["espeak", "-v", "en-uk-rp+f3", "-p", "60", text],
                    timeout=10,
                    check=True
                )
                return True
            except (subprocess.SubprocessError, FileNotFoundError):
                pass
            
            print("❌ No TTS engine available. Install Piper or spd-say.")
            return False
            
        except Exception as e:
            print(f"Linux TTS failed: {e}")
            return False

    @staticmethod
    def get_audio_info():
        """Get Linux audio system info"""
        try:
            print("🔍 Checking audio devices...")
            subprocess.run(["arecord", "--list-devices"], timeout=5)
            print("---")
            subprocess.run(["aplay", "--list-devices"], timeout=5)
        except:
            print("Audio device listing not available")

# Create instance
audio = LinuxAudio()
