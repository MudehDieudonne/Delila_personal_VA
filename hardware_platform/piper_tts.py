import os
import subprocess
import tempfile
from pathlib import Path

class PiperTTS:
    """
    High-quality neural TTS using Piper.
    Provides human-like voice synthesis for Queen Delila.
    """
    def __init__(self, model_path=None):
        self.base_dir = Path(__file__).parent.parent
        self.voices_dir = self.base_dir / "voices"
        
        # Default to Amy voice (feminine, natural)
        if model_path is None:
            self.model_path = self.voices_dir / "en_US-amy-medium.onnx"
        else:
            self.model_path = Path(model_path)
        
        self.available = self.model_path.exists()
        
        if not self.available:
            print(f"⚠️  Piper voice model not found at {self.model_path}")
            print(f"   Run: wget https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0/en/en_US/amy/medium/en_US-amy-medium.onnx -P voices/")
    
    def speak(self, text: str) -> bool:
        """
        Synthesize speech from text using Piper neural TTS.
        Returns True if successful, False otherwise.
        """
        if not self.available:
            return False
        
        try:
            # Use Piper via command line (most reliable method)
            # Create a temporary WAV file for output
            with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tmp_file:
                output_path = tmp_file.name
            
            # Run piper with the model
            process = subprocess.run(
                ['piper', '--model', str(self.model_path), '--output_file', output_path],
                input=text.encode('utf-8'),
                capture_output=True,
                timeout=10
            )
            
            if process.returncode == 0:
                # Play the generated audio
                subprocess.run(['aplay', output_path], 
                             stdout=subprocess.DEVNULL, 
                             stderr=subprocess.DEVNULL,
                             timeout=30)
                
                # Clean up
                os.unlink(output_path)
                return True
            else:
                print(f"⚠️  Piper TTS failed: {process.stderr.decode()}")
                os.unlink(output_path)
                return False
                
        except FileNotFoundError:
            print("⚠️  'piper' command not found. Trying Python library...")
            return self._speak_via_library(text)
        except Exception as e:
            print(f"⚠️  Piper TTS error: {e}")
            if 'output_path' in locals():
                try:
                    os.unlink(output_path)
                except:
                    pass
            return False
    
    def _speak_via_library(self, text: str) -> bool:
        """
        Fallback: Use Piper Python library directly.
        """
        try:
            from piper import PiperVoice
            import wave
            import numpy as np
            
            # Load voice model
            voice = PiperVoice.load(str(self.model_path))
            
            # Create temporary WAV file
            with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tmp_file:
                output_path = tmp_file.name
            
            # Synthesize speech
            with wave.open(output_path, 'wb') as wav_file:
                voice.synthesize(text, wav_file)
            
            # Play audio
            subprocess.run(['aplay', output_path],
                         stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL,
                         timeout=30)
            
            # Clean up
            os.unlink(output_path)
            return True
            
        except ImportError:
            print("⚠️  Piper library not available")
            return False
        except Exception as e:
            print(f"⚠️  Piper library error: {e}")
            return False
