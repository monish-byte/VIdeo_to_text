import json
import subprocess
import os

VIDEO_FILE = "video.mp4"
SEGMENTS_FILE = "segments_subtitles.json"
OUTPUT_DIR = "frames"

os.makedirs(OUTPUT_DIR, exist_ok=True)

with open(SEGMENTS_FILE, "r", encoding="utf-8") as f:
    segments = json.load(f)

def time_to_seconds(t):
    h, m, s = t.split(":")
    return int(h) * 3600 + int(m) * 60 + int(float(s))

for seg in segments:
    start = time_to_seconds(seg["start_time"])
    end = time_to_seconds(seg["end_time"])
    mid = (start + end) // 2

    output_image = os.path.join(
        OUTPUT_DIR, f"frame_{mid:06d}.jpg"
    )

    cmd = [
        "ffmpeg",
        "-ss", str(mid),
        "-i", VIDEO_FILE,
        "-frames:v", "1",
        "-q:v", "2",
        output_image,
        "-y"
    ]

    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

print("✅ Frame extraction complete. Images saved in 'frames/' folder.")
