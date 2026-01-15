import os
import json
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration
import torch

FRAMES_DIR = "frames"
OUTPUT_FILE = "frames_descriptions.json"

print("🔄 Loading BLIP model (first time may take a minute)...")

processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

model.eval()

results = []

for filename in sorted(os.listdir(FRAMES_DIR)):
    if not filename.lower().endswith(".jpg"):
        continue

    frame_path = os.path.join(FRAMES_DIR, filename)
    image = Image.open(frame_path).convert("RGB")

    inputs = processor(image, return_tensors="pt")

    with torch.no_grad():
        output = model.generate(**inputs, max_length=40)

    caption = processor.decode(output[0], skip_special_tokens=True)

    timestamp = int(filename.replace("frame_", "").replace(".jpg", ""))

    results.append({
        "timestamp_seconds": timestamp,
        "visual_action": caption
    })

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print("✅ Visual descriptions complete. File created:", OUTPUT_FILE)
