import os

class DelilaSTT:
    def __init__(self, model_name="base"):
        """
        Initialize Delila's Ears (STT).
        Attempts to load Whisper, falls back to Lite mode if space/memory is limited.
        """
        try:
            import whisper
            print(f"👂 Delila is sharpening her hearing (Loading Whisper {model_name})...")
            self.model = whisper.load_model(model_name)
            self.lite_mode = False
        except (ImportError, Exception) as e:
            print(f"⚠️ Delila is in 'Lite Hearing' mode: {e}")
            self.model = None
            self.lite_mode = True

    def transcribe(self, audio_path):
        """
        Transcribe audio file to text.
        """
        if self.lite_mode:
            return "Note: Delila is in Lite Hearing mode. Full STT requires more disk space, my King."

        if not os.path.exists(audio_path):
            return "Error: Audio file not found."
            
        print(f"👂 Delila is listening to the recording: {audio_path}")
        result = self.model.transcribe(audio_path)
        return result["text"].strip()
