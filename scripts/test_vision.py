from colony.queen import Queen
import os

def test_vision():
    print("👑 Initializing Queen for Vision & Perception Test...")
    queen = Queen()
    
    vision = queen.generals["Vision"]
    print(f"👁️ Testing General: {vision.name}")
    
    # 1. Test Screenshot Capture
    print("\n--- Test: Desktop Screenshot ---")
    screen_path = vision.capture_screen()
    if os.path.exists(screen_path):
        print(f"✅ Success: Screenshot captured at {screen_path}")
    else:
        print(f"❌ Error: Screenshot capture failed: {screen_path}")
        
    # 2. Test Vision Analysis (Mocked if model 404s, but let's try real call)
    print("\n--- Test: Visual Analysis ---")
    description = vision.analyze_image(screen_path, prompt="Describe what you see on my screen.")
    print(f"IRIS SAYS: {description}")
    
    print("\n✅ Vision & Perception Test Complete")

if __name__ == "__main__":
    test_vision()
