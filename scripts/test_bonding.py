from colony.queen import Queen

def test_bonding():
    print("👑 Initializing Queen for Bonding & Intelligence Test...")
    queen = Queen()
    
    bonding = queen.generals["Bonding"]
    print(f"🌹 Testing General: {bonding.name}")
    
    # 1. Test Diagnosis
    king_message = "I am a bit stressed today with these market fluctuations, but I'm ready to push forward."
    print(f"\n--- Test: Diagnose King ---")
    diagnosis = bonding.diagnose_king(king_message)
    print(f"DIAGNOSIS:\n{diagnosis}")
    
    # 2. Test Briefing
    print(f"\n--- Test: Generate Intelligence Briefing ---")
    briefing = bonding.generate_briefing()
    print(f"BRIEFING:\n{briefing}")
    
    print("\n✅ Bonding & Intelligence Test Complete")

if __name__ == "__main__":
    test_bonding()
