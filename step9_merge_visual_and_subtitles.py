import json
from datetime import timedelta

with open("segments_subtitles.json", "r", encoding="utf-8") as f:
    segments = json.load(f)

with open("frames_descriptions.json", "r", encoding="utf-8") as f:
    visuals = json.load(f)

def to_seconds(t):
    h, m, s = t.split(":")
    return int(h) * 3600 + int(m) * 60 + int(float(s))

final_output = []

for seg in segments:
    start_sec = to_seconds(seg["start_time"])
    end_sec = to_seconds(seg["end_time"])

    visual_text = ""

    for v in visuals:
        if start_sec <= v["timestamp_seconds"] < end_sec:
            visual_text = v["visual_action"]
            break

    combined_text = (
        f"Between {seg['start_time']} and {seg['end_time']}, "
        f"{visual_text}. "
        f"During this time, the speaker explains: {seg['subtitle_text']}"
    )

    final_output.append({
        "start_time": seg["start_time"],
        "end_time": seg["end_time"],
        "combined_text": combined_text
    })

with open("final_segments_for_search_ai.json", "w", encoding="utf-8") as f:
    json.dump(final_output, f, indent=2, ensure_ascii=False)

print("✅ Merge complete. File created: final_segments_for_search_ai.json")
