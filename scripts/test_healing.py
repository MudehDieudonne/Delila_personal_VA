from colony.queen import Queen
import os

def test_self_healing():
    print("👑 Initializing Queen for Self-Healing Test...")
    queen = Queen()
    
    evolution = queen.generals["Evolution"]
    vision = queen.generals["Vision"]
    print(f"🧬 Testing General: {evolution.name}")
    
    # 1. Simulate problematic state (creating dummy snapshots)
    print("\n--- Test Phase 1: High Resource Pressure Simulation ---")
    os.makedirs(vision.snapshots_dir, exist_ok=True)
    for i in range(5):
        with open(os.path.join(vision.snapshots_dir, f"test_shot_{i}.jpg"), "w") as f:
            f.write("dummy data")
            
    print(f"📦 Created {len(os.listdir(vision.snapshots_dir))} dummy snapshots.")
    
    # 2. Trigger Health Monitor
    print("\n--- Test Phase 2: Autonomous Health Scan ---")
    # We will temporarily mock diagnostic values to force a healing trigger
    # since we can't easily fill the actual disk to 85% in a safe test.
    print("🔍 Forcing a 'High Disk' issue for testing...")
    
    # Manually trigger healing by passing the issue
    healing_report = evolution.perform_healing(["High disk usage detected in snapshot directory."])
    print(f"AURELIA REPORTS: {healing_report}")
    
    # 3. Verify Cleanup
    remaining = len(os.listdir(vision.snapshots_dir))
    print(f"📦 Remaining snapshots after healing: {remaining}")
    
    if remaining == 0:
        print("✅ Success: Self-healing purged the snapshots.")
    else:
        print("⚠️ Warning: Self-healing failed to clear all files.")
        
    print("\n✅ Self-Healing Test Complete")

if __name__ == "__main__":
    test_self_healing()
