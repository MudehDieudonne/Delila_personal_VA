import whisper
import os

class DelilaSTT:
    def __init__(self, model_name="base"):
        """
        Initialize Delila's Ears (STT) using Whisper.
        'base' is good for local performance.
        """
        print(f"👂 Delila is sharpening her hearing (Loading Whisper {model_name})...")
        self.model = whisper.load_model(model_name)

    def transcribe(self, audio_path):
        """
        Transcribe audio file to text.
        """
        if not os.path.exists(audio_path):
            return "Error: Audio file not found."
            
        print(f"👂 Delila is listening to the recording: {audio_path}")
        result = self.model.transcribe(audio_path)
        return result["text"].strip()
