"""Word-level timestamps for a voiceover (faster-whisper).
Usage: python3 transcribe.py PROJECT/voiceover.mp3 PROJECT/words.json [--model small] [--lang en]
Prints one line per sentence-ish segment, then every word as word@start.
"""
import sys, json, shutil, subprocess, argparse
import numpy as np
from faster_whisper import WhisperModel

def ffmpeg_bin():
    f = shutil.which("ffmpeg")
    if f: return f
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()

ap = argparse.ArgumentParser(); ap.add_argument("audio"); ap.add_argument("out")
ap.add_argument("--model", default="small"); ap.add_argument("--lang", default=None)
a = ap.parse_args()
pcm = np.frombuffer(subprocess.run([ffmpeg_bin(), "-v", "error", "-i", a.audio, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                   capture_output=True, check=True).stdout, np.float32)
segs, info = WhisperModel(a.model, device="cpu", compute_type="int8").transcribe(pcm, word_timestamps=True, language=a.lang)
words = []
for s in segs:
    print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text.strip()}")
    words += [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for w in s.words]
json.dump(words, open(a.out, "w"), indent=0)
print(f"\n{len(words)} words, audio {len(pcm) / 16000:.2f}s, language {info.language}")
print(" ".join(f"{w['w']}@{w['s']}" for w in words))
