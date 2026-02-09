import os
import time
from colony.queen import Queen

def test_neural_coding():
    print("👑 Initializing Queen for Neural Coding & Self-Healing Test...")
    queen = Queen()
    
    evolution = queen.generals["Evolution"]
    print(f"🧬 Testing General: {evolution.name}")
    
    # 1. Simulate a Bug in error.log
    print("\n--- Test Phase 1: Bug Detection ---")
    error_content = """
Traceback (most recent call last):
  File "main.py", line 42, in <module>
    audio_path = delila_ww.record_command(duration=5)
  File "wake_word.py", line 55, in record_command
    with wave.open(output_path, 'wb') as wf:
FileNotFoundError: [Errno 2] No such file or directory: 'command.wav'
"""
    with open("error.log", "w") as f:
        f.write(error_content)
        
    print("🦟 Simulated a 'FileNotFoundError' in error.log.")
    
    # 2. Trigger Health Monitor (which triggers Audit)
    print("\n--- Test Phase 2: Neural Debugging & Synthesis ---")
    health_report = evolution.monitor_health()
    print(f"AURELIA'S RESPONSE: {health_report}")
    
    if "Synthesized neural patch" in health_report:
        print("✅ Success: Aurelia detected the bug and synthesized a patch.")
    else:
        print("❌ Error: Aurelia missed the bug or failed to synthesize a fix.")
        
    # 3. Performance Check
    print("\n--- Test Phase 3: Performance Audit ---")
    diag = evolution.run_diagnostics()
    print(f"Performance Stats: CPU {diag['CPU_Usage']}%, MEM {diag['Memory_Used']}%")
    
    # Cleanup
    if os.path.exists("error.log"):
        os.remove("error.log")
        
    print("\n✅ Neural Coding & Self-Healing Test Complete")

if __name__ == "__main__":
    test_neural_coding()
