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
        """TTS on Linux"""
        try:
            # Try multiple TTS engines
            engines = [
                ["espeak", text],
                ["spd-say", text],
                ["festival", "--tts"]  # Would need input via pipe
            ]
            
            for engine_cmd in engines:
                try:
                    if engine_cmd[0] == "festival":
                        # Festival needs text via stdin
                        process = subprocess.Popen(engine_cmd, stdin=subprocess.PIPE)
                        process.communicate(input=text.encode())
                    else:
                        subprocess.run(engine_cmd, timeout=10)
                    return True
                except (subprocess.SubprocessError, FileNotFoundError):
                    continue
            
            print("No TTS engine found. Install: sudo apt install espeak")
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
