from pathlib import Path
import librosa
import numpy as np

# Directories
BASE_DIR = Path(__file__).resolve().parent
IN_DIR = BASE_DIR / "in"
OUT_DIR = BASE_DIR / ".." / "src" / "songs"

# Resolution (50 fps = 20 ms per step).
FPS = 50
# Samples per second in the audio file that will be used to calculate the RMS envelope.
SAMPLE_RATE = 8000
# Power curve applied after peak normalization
# < 1.0 boosts quiet/mid levels
# 1.0 is linear
# > 1.0 emphasizes loud peaks
GAMMA = 0.5

# Supported audio file extensions.
AUDIO_EXTS = {".mp3", ".wav", ".ogg", ".flac", ".m4a", ".aac"}


def extract_envelope(audio_path: Path) -> bytes:
    """
    Extracts the RMS envelope of an audio file and returns it as a byte array, where:
    - The first byte is the FPS.
    - The following bytes are the envelope values, normalized to 0-100.
    """
    y, sr = librosa.load(audio_path, sr=SAMPLE_RATE, mono=True)
    hop = int(sr / FPS)
    env = librosa.feature.rms(y=y, frame_length=hop, hop_length=hop)[0]

    peak = env.max()
    if peak > 0:
        env = (env / peak) ** GAMMA
    else:
        env = np.zeros_like(env)

    scaled = np.clip(np.rint(env * 100), 0, 100).astype(np.uint8)
    return bytes([FPS]) + scaled.tobytes()


def main() -> None:
    """
    Process all audio files in the input directory and save the extracted envelopes to the output directory.
    """
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    if not IN_DIR.is_dir():
        raise FileNotFoundError(f"Input directory not found: {IN_DIR}")

    songs = sorted(
        p for p in IN_DIR.iterdir()
        if p.is_file() and p.suffix.lower() in AUDIO_EXTS
    )

    for song in songs:
        out_path = OUT_DIR / f"{song.stem}.bin"
        payload = extract_envelope(song)
        with open(out_path, "wb") as f:
            f.write(payload)


if __name__ == "__main__":
    main()