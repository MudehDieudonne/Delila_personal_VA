import os
import sys
import time
import pvporcupine
from pvrecorder import PvRecorder
from dotenv import load_dotenv

load_dotenv()

class DelilaWakeWord:
    def __init__(self, access_key, keyword_path=None):
        """
        Initialize Delila's Wake Word detection.
        'Arise Delila' will be the target keyword.
        """
        self.access_key = access_key
        # For now, using a default built-in keyword if path not provided.
        # User will eventually provide the 'Arise Delila' .ppn file.
        keywords = ['porcupine'] if keyword_path is None else [keyword_path]
        
        try:
            self.porcupine = pvporcupine.create(
                access_key=self.access_key,
                keywords=keywords if keyword_path is None else None,
                keyword_paths=[keyword_path] if keyword_path else None
            )
            self.recorder = PvRecorder(device_index=-1, frame_length=self.porcupine.frame_length)
        except Exception as e:
            print(f"❌ Failed to initialize Porcupine: {e}")
            raise

    def start_listening(self):
        print("👑 Delila's ears are active... (Awaiting 'Arise Delila')")
        self.recorder.start()

    def check_for_wake_word(self):
        """
        Check a single frame for the wake word.
        Returns True if detected.
        """
        pcm = self.recorder.read()
        keyword_index = self.porcupine.process(pcm)
        if keyword_index >= 0:
            print("✨ 'Arise Delila' detected! How may I serve you, my King?")
            return True
        return False

    def record_command(self, duration=5, output_path="command.wav"):
        """
        Record the King's command after wake word detection.
        """
        import wave
        import struct
        
        print(f"🎤 Recording command for {duration} seconds...")
        frames = []
        start_time = time.time()
        
        while time.time() - start_time < duration:
            frames.extend(self.recorder.read())
            
        # Write to WAV
        with wave.open(output_path, 'wb') as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2) # 16-bit
            wf.setframerate(self.porcupine.sample_rate)
            wf.writeframes(struct.pack("h" * len(frames), *frames))
            
        print(f"✅ Command saved to {output_path}")
        return output_path

    def stop_listening(self):
        self.recorder.stop()

    def listen(self):
        """Blocking version for testing"""
        self.start_listening()
        try:
            while True:
                if self.check_for_wake_word():
                    return True
        except KeyboardInterrupt:
            print("Stopping...")
        finally:
            self.stop_listening()

    def cleanup(self):
        self.recorder.delete()
        self.porcupine.delete()

if __name__ == "__main__":
    # Test stub
    ACCESS_KEY = os.getenv("PICOVOICE_ACCESS_KEY") or os.getenv("PORCUPINE_ACCESS_KEY")
    if not ACCESS_KEY:
        print("⚠️  PICOVOICE_ACCESS_KEY or PORCUPINE_ACCESS_KEY not found in .env")
    else:
        dww = DelilaWakeWord(ACCESS_KEY)
        try:
            dww.listen()
        finally:
            dww.cleanup()
