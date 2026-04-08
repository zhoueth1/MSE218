import cv2
import os

video_path = "new.mov"   # .mp4 or .mov
output_folder = "frames_out"
interval_seconds = 1

if not os.path.isfile(video_path):
  raise FileNotFoundError(f"File not found: {video_path}")

ext = os.path.splitext(video_path)[1].lower()
if ext not in [".mp4", ".mov", ".avi", ".mkv"]:
  raise ValueError(f"Unsupported file extension: {ext}")

os.makedirs(output_folder, exist_ok=True)

cap = cv2.VideoCapture(video_path)
if not cap.isOpened():
  raise IOError(f"Could not open video: {video_path}")

fps = cap.get(cv2.CAP_PROP_FPS)
if fps <= 0:
  raise ValueError("Could not read FPS from video.")

frame_interval = int(round(fps * interval_seconds))

frame_count = 0
saved_count = 1

while True:
  ret, frame = cap.read()
  if not ret:
    break

  if frame_count % frame_interval == 0:
    filename = os.path.join(output_folder, f"frame_{saved_count:04d}.png")
    cv2.imwrite(filename, frame)
    print(f"Saved: {filename}")
    saved_count += 1

  frame_count += 1

cap.release()
print("Done.")