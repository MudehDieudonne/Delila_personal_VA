import os
import time
from wake_word import DelilaWakeWord
from colony.queen import Queen
from dotenv import load_dotenv
from status_server import start_server_thread, update_state, get_manual_command

load_dotenv()


def verify_king_identity(queen, audio_path):
    """
    Identity modes:
    - off: disable checks
    - voice: require voice match if enrolled
    - face: require face match if enrolled
    - voice_and_face: require both when enrolled
    """
    mode = os.getenv("DELILA_IDENTITY_MODE", "voice_and_face").strip().lower()
    if mode == "off":
        return True, "Identity checks disabled."

    decisions = []

    if mode in {"voice", "voice_and_face"} and queen.identity.voice_profile_path.exists():
        voice_decision = queen.identity.verify_voice(audio_path)
        decisions.append(voice_decision)

    if mode in {"face", "voice_and_face"} and queen.identity.face_profile_path.exists():
        image_path = queen.generals["Vision"].capture_snapshot()
        if "❌" in image_path:
            return False, f"Face verification failed: {image_path}"
        face_decision = queen.identity.verify_face(image_path)
        decisions.append(face_decision)

    if not decisions:
        return True, "No enrolled identity profile for selected mode."

    failed = [d for d in decisions if not d.verified]
    if failed:
        reasons = "; ".join(f"{d.modality}: {d.reason}" for d in failed)
        return False, reasons

    return True, "Identity verified."


def choose_final_response(intent, decision, response_text):
    """
    Prefer action-oriented Queen decisions, but keep natural chat for general queries.
    """
    if not decision:
        return response_text

    default_decision = "I'm checking for new opportunities right now."
    if intent == "general" and decision.strip() == default_decision:
        return response_text

    return decision

def main():
    # 1. Start UI Status Server
    start_server_thread()
    update_state({"status": "Booting", "thought": "Initializing Colony leadership..."})
    
    print("🚀 Initializing Delil-VA: The Queen's Colony...")
    
    access_key = os.getenv("PICOVOICE_ACCESS_KEY") or os.getenv("PORCUPINE_ACCESS_KEY")
    if not access_key:
        print("❌ Error: PICOVOICE_ACCESS_KEY or PORCUPINE_ACCESS_KEY must be set in .env")
        return

    # 1. Wake Word Layer
    try:
        delila_ww = DelilaWakeWord(access_key)
        queen = Queen()
        
        # 1. Wake Word Layer
        delila_ww.start_listening()
        
        last_health_check = 0
        health_check_interval = 30 # Check health every 30 seconds
        
        while True:
            # 0. Autonomous Self-Healing Check (Throttled)
            if time.time() - last_health_check > health_check_interval:
                health_report = queen.generals["Evolution"].monitor_health()
                if "Healing Complete" in health_report:
                    print(f"🧬 System Alert: {health_report}")
                    # Update UI state if needed
                    update_state({"thought": f"Evolutionary Adjustment: {health_report}"})
                last_health_check = time.time()

            # Check for Voice Wake Word
            ww_detected = delila_ww.check_for_wake_word()
            
            # Check for Manual GUI Commands
            manual_cmd = get_manual_command()
            
            if ww_detected or manual_cmd:
                # 2. Sensing Layer (STT)
                if manual_cmd:
                    user_text = manual_cmd
                    print(f"📥 King sent a manual command: {user_text}")
                else:
                    update_state({"status": "Listening", "thought": "Awaiting King's command..."})
                    # 2. Sensing Layer: Record real audio
                    audio_path = delila_ww.record_command(duration=5)

                    # Identity Gate
                    is_verified, reason = verify_king_identity(queen, audio_path)
                    if not is_verified:
                        denial = "Identity verification failed. Command denied until the King is verified."
                        print(f"🛑 Identity verification failed: {reason}")
                        update_state(
                            {
                                "status": "Denied",
                                "thought": reason,
                                "last_response": denial,
                            }
                        )
                        queen.voice.speak(denial)
                        time.sleep(1)
                        delila_ww.start_listening()
                        continue
                    
                    # 3. Transcribe audio
                    update_state({"status": "Transcribing", "thought": "Transcribing the King's words..."})
                    user_text = queen.ears.transcribe(audio_path)
                    print(f"📥 Transcribed Command: {user_text}")
                
                update_state({"last_command": user_text})
                
                # 3. Reasoning Layer (NLP)
                update_state({"status": "Thinking", "thought": f"Analyzing intent: {user_text}"})
                intent, response_text = queen.brain.process_intent(user_text)
                
                # 4. Action Layer
                decision = queen.think(user_text)
                print(f"🧠 Queen's Decision: {decision}")
                update_state({"thought": decision})
                final_response = choose_final_response(intent, decision, response_text)
                
                # 5. Output Layer (TTS)
                update_state({"status": "Speaking", "last_response": final_response})
                queen.voice.speak(final_response)
                
                # 6. Procreation Layer
                if "birthed" in decision.lower() or "finance" in decision.lower():
                     queen.give_birth("Capital-X", "Commander", "Aggressive Wealth Growth")
                     update_state({"colony_size": len(queen.colony["Generals"]) + len(queen.colony["Commanders"])})
                
                time.sleep(1) # Brief pause before returning to ears-active
                delila_ww.start_listening() 
            
            # Prevent high CPU polling
            time.sleep(0.01)
    except Exception as e:
        print(f"💥 Fatal error: {e}")
    finally:
        if 'delila_ww' in locals():
            delila_ww.cleanup()

if __name__ == "__main__":
    main()
