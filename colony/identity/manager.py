import json
import os
import wave
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Optional, Tuple


@dataclass
class IdentityDecision:
    verified: bool
    modality: str
    score: float
    threshold: float
    reason: str


class IdentityManager:
    """
    Local identity layer for King verification.
    Uses lightweight local biometric signatures (voice, face) with graceful fallback.
    """

    def __init__(self, identity_home: Optional[str] = None):
        self.identity_dir = self._resolve_identity_dir(identity_home)
        self.identity_dir.mkdir(parents=True, exist_ok=True)
        self.voice_profile_path = self.identity_dir / "voice_profile.json"
        self.face_profile_path = self.identity_dir / "face_profile.json"

    def _resolve_identity_dir(self, identity_home: Optional[str]) -> Path:
        if identity_home:
            return Path(identity_home).expanduser()

        env_home = os.environ.get("DELILA_HOME")
        if env_home:
            return Path(env_home).expanduser() / "identity"

        default = Path.home() / ".delila" / "identity"
        try:
            default.mkdir(parents=True, exist_ok=True)
            return default
        except Exception:
            return Path.cwd() / ".delila" / "identity"

    def _vector_similarity(self, vec_a: Dict[str, float], vec_b: Dict[str, float]) -> float:
        keys = sorted(set(vec_a.keys()) & set(vec_b.keys()))
        if not keys:
            return 0.0

        # Convert absolute distance into bounded similarity score [0,1].
        total = 0.0
        for key in keys:
            total += abs(vec_a[key] - vec_b[key])
        mean_distance = total / len(keys)
        return max(0.0, 1.0 - mean_distance)

    def _extract_voice_signature(self, audio_path: str) -> Dict[str, float]:
        with wave.open(audio_path, "rb") as wav_file:
            nframes = wav_file.getnframes()
            sample_width = wav_file.getsampwidth()
            framerate = wav_file.getframerate()
            nchannels = wav_file.getnchannels()
            raw = wav_file.readframes(nframes)

        if sample_width != 2:
            raise ValueError("Only 16-bit PCM WAV is supported for identity enrollment.")
        if nchannels < 1:
            raise ValueError("Invalid audio channels.")

        import struct

        samples = struct.unpack("<" + "h" * (len(raw) // 2), raw)
        if not samples:
            raise ValueError("Audio has no usable samples.")

        abs_samples = [abs(x) for x in samples]
        mean_amp = sum(abs_samples) / len(abs_samples) / 32768.0
        energy = sum((x / 32768.0) ** 2 for x in samples) / len(samples)
        zero_crossings = 0
        prev = samples[0]
        for current in samples[1:]:
            if (prev >= 0 > current) or (prev < 0 <= current):
                zero_crossings += 1
            prev = current
        zcr = zero_crossings / max(1, len(samples) - 1)
        duration = nframes / max(1, framerate)

        return {
            "mean_amp": float(mean_amp),
            "energy": float(energy),
            "zcr": float(zcr),
            "duration": float(duration),
        }

    def enroll_voice(self, audio_path: str) -> Tuple[bool, str]:
        if not os.path.exists(audio_path):
            return False, f"Voice enrollment failed: file not found ({audio_path})"

        try:
            signature = self._extract_voice_signature(audio_path)
            payload = {"modality": "voice", "signature": signature}
            self.voice_profile_path.write_text(json.dumps(payload, indent=2))
            return True, f"Voice profile enrolled at {self.voice_profile_path}"
        except Exception as exc:
            return False, f"Voice enrollment failed: {exc}"

    def verify_voice(self, audio_path: str, threshold: float = 0.92) -> IdentityDecision:
        if not self.voice_profile_path.exists():
            return IdentityDecision(False, "voice", 0.0, threshold, "Voice profile not enrolled.")
        if not os.path.exists(audio_path):
            return IdentityDecision(False, "voice", 0.0, threshold, "Audio path does not exist.")

        try:
            enrolled = json.loads(self.voice_profile_path.read_text())
            candidate = self._extract_voice_signature(audio_path)
            score = self._vector_similarity(enrolled.get("signature", {}), candidate)
            verified = score >= threshold
            reason = "Voice match verified." if verified else "Voice mismatch."
            return IdentityDecision(verified, "voice", score, threshold, reason)
        except Exception as exc:
            return IdentityDecision(False, "voice", 0.0, threshold, f"Voice verification failed: {exc}")

    def _extract_face_signature(self, image_path: str) -> Dict[str, float]:
        import cv2

        image = cv2.imread(image_path)
        if image is None:
            raise ValueError("Unable to read image.")

        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        faces = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(80, 80))
        if len(faces) == 0:
            raise ValueError("No face detected in image.")

        # Use the largest detected face.
        x, y, w, h = sorted(faces, key=lambda f: f[2] * f[3], reverse=True)[0]
        roi = gray[y : y + h, x : x + w]
        mean = float(roi.mean() / 255.0)
        std = float(roi.std() / 255.0)
        hist = cv2.calcHist([roi], [0], None, [16], [0, 256]).flatten()
        hist = hist / max(1.0, float(hist.sum()))

        signature = {"mean": mean, "std": std}
        for idx, value in enumerate(hist.tolist()):
            signature[f"h{idx}"] = float(value)
        return signature

    def enroll_face(self, image_path: str) -> Tuple[bool, str]:
        if not os.path.exists(image_path):
            return False, f"Face enrollment failed: file not found ({image_path})"

        try:
            signature = self._extract_face_signature(image_path)
            payload = {"modality": "face", "signature": signature}
            self.face_profile_path.write_text(json.dumps(payload, indent=2))
            return True, f"Face profile enrolled at {self.face_profile_path}"
        except Exception as exc:
            return False, f"Face enrollment failed: {exc}"

    def verify_face(self, image_path: str, threshold: float = 0.88) -> IdentityDecision:
        if not self.face_profile_path.exists():
            return IdentityDecision(False, "face", 0.0, threshold, "Face profile not enrolled.")
        if not os.path.exists(image_path):
            return IdentityDecision(False, "face", 0.0, threshold, "Image path does not exist.")

        try:
            enrolled = json.loads(self.face_profile_path.read_text())
            candidate = self._extract_face_signature(image_path)
            score = self._vector_similarity(enrolled.get("signature", {}), candidate)
            verified = score >= threshold
            reason = "Face match verified." if verified else "Face mismatch."
            return IdentityDecision(verified, "face", score, threshold, reason)
        except Exception as exc:
            return IdentityDecision(False, "face", 0.0, threshold, f"Face verification failed: {exc}")

    def has_enrolled_identity(self) -> bool:
        return self.voice_profile_path.exists() or self.face_profile_path.exists()
