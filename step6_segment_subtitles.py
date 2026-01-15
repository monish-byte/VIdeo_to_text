import pysrt
import json
from datetime import timedelta

SEGMENT_LENGTH = 30  # seconds

subs = pysrt.open("audio.srt")

def to_seconds(t):
    return t.hours * 3600 + t.minutes * 60 + t.seconds + t.milliseconds / 1000

segments = {}

for sub in subs:
    start_sec = int(to_seconds(sub.start))
    end_sec = int(to_seconds(sub.end))
    text = sub.text.replace("\n", " ")

    segment_index = start_sec // SEGMENT_LENGTH
    segment_start = segment_index * SEGMENT_LENGTH
    segment_end = segment_start + SEGMENT_LENGTH

    key = (segment_start, segment_end)

    if key not in segments:
        segments[key] = []

    segments[key].append(text)

output = []

for (start, end), texts in sorted(segments.items()):
    output.append({
        "start_time": str(timedelta(seconds=start)),
        "end_time": str(timedelta(seconds=end)),
        "subtitle_text": " ".join(texts)
    })

with open("segments_subtitles.json", "w", encoding="utf-8") as f:
    json.dump(output, f, indent=2, ensure_ascii=False)

print("✅ Subtitle segmentation complete. File created: segments_subtitles.json")
