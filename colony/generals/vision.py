import os
import time
from colony.queen import BaseAgent

class VisionGeneral(BaseAgent):
    def __init__(self, name="Iris", brain=None):
        super().__init__(name, "General", "Visual Perception and Image Analysis")
        self.brain = brain
        self.snapshots_dir = os.path.expanduser("~/.delila/vision/snapshots")
        os.makedirs(self.snapshots_dir, exist_ok=True)

    def capture_snapshot(self):
        """Captures a snapshot from the webcam."""
        import cv2
        print(f"👁️ {self.name} is opening her eyes (Webcam)...")
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            return "❌ Error: Could not open webcam."
            
        ret, frame = cap.read()
        if ret:
            filename = f"webcam_{int(time.time())}.jpg"
            filepath = os.path.join(self.snapshots_dir, filename)
            cv2.imwrite(filepath, frame)
            cap.release()
            print(f"✅ Snapshot saved: {filepath}")
            return filepath
        cap.release()
        return "❌ Error: Could not capture image."

    def capture_screen(self):
        """Captures a screenshot of the desktop."""
        try:
            import pyautogui
            print(f"🖥️ {self.name} is looking at the screen...")
            filename = f"screen_{int(time.time())}.png"
            filepath = os.path.join(self.snapshots_dir, filename)
            screenshot = pyautogui.screenshot()
            screenshot.save(filepath)
            print(f"✅ Screenshot saved: {filepath}")
            return filepath
        except Exception as e:
            print(f"⚠️ {self.name} cannot see the display: {e}")
            return f"❌ Error: Display connection failed. ({e})"

    def analyze_image(self, image_path, prompt="What do you see in this image?"):
        """
        Analyzes an image using a Vision LLM (e.g. Llava or Moondream via Ollama).
        """
        if not self.brain:
            return "My analytical sight is dimmed without my Brain, my King."

        print(f"🧠 {self.name} is analyzing the image with the Queen's Brain...")
        
        # Integration logic for Ollama vision models
        # This assumes the DelilaNLP.brain holds the connection logic
        try:
             # We use the same _get_ollama_response but with images
             # Note: Python's 'requests' needs base64 for images in Ollama
             import base64
             with open(image_path, "rb") as image_file:
                 img_str = base64.b64encode(image_file.read()).decode('utf-8')
             
             # Overriding the prompt for vision
             vision_prompt = f"""You are Delila's eyes. The King has asked: {prompt}
             Analyze this image carefully and report back to the Queen.
             Be concise but descriptive.
             """
             
             # This is a specialized call to Ollama with an image array
             payload = {
                 "model": "llava:7b", # Or moondream
                 "prompt": vision_prompt,
                 "stream": False,
                 "images": [img_str]
             }
             
             import requests
             response = requests.post("http://localhost:11434/api/generate", json=payload)
             result = response.json()
             return result.get("response", "I see something, but I cannot quite describe it.")
             
        except Exception as e:
            return f"❌ Vision Analysis failed: {e}"

    def describe_world(self):
        """Higher level command: Capture and Describe."""
        path = self.capture_snapshot()
        if "❌" in path:
            return path
        return self.analyze_image(path)
