import os
from hardware_platform.detector import get_platform_module

class DelilaTTS:
    def __init__(self, voice_profile="authoritative"):
        """
        Delila's Voice (TTS).
        Uses system-specific hardware platform for reliable output.
        """
        self.voice_profile = voice_profile
        self.platform = get_platform_module()
        print(f"🗣️ Delila is preparing her voice (Profile: {voice_profile})...")

    def speak(self, text):
        """
        Convert text to audible speech using the best available engine.
        """
        print(f"👑 Delila says: \"{text}\"")
        try:
            # Use the platform-specific audio driver (e.g., LinuxAudio)
            success = self.platform.audio.text_to_speech(text)
            if not success:
                print("⚠️  Queen's voice failed to resonate (TTS issue).")
            return success
        except Exception as e:
            print(f"⚠️ TTS Error: {e}")
            return False
