#!/usr/bin/env python3
"""
YOLO Live Viewer with Task Queue (USB webcam).
- Detects objects with YOLOv11
- Estimates distance using focal length + real-world height
- Adds tasks into a FIFO queue (only once per object type)
- Executes tasks manually when you press ENTER
- Shows task list on screen
Press 'q' to quit, ENTER to execute next task
"""

import os
import cv2
import typing_extensions as _te  # keeps torch happy on some builds
from collections import deque
from ultralytics import YOLO

# ------------------ Settings ------------------
WEIGHTS = "/home/joud/Downloads/weights.pt"  # path to your YOLO model
CONF = 0.25                                  # confidence threshold
IMGSZ = 640                                  # inference image size
CAMERA_INDEX = 0                             # 0 = first USB cam
FOCAL_LENGTH = 800                           # approx focal length (calibrate for accuracy)

# Real object heights in cm
REAL_HEIGHTS = {
    "greenbox": 13,
    "redbox": 13,
    "xparking": 10
}
# ----------------------------------------------

# Check weights path
assert os.path.exists(WEIGHTS), f"❌ Missing weights file: {WEIGHTS}"

# Open USB webcam
cap = cv2.VideoCapture(CAMERA_INDEX)
if not cap.isOpened():
    raise SystemExit(f"❌ Can't open USB camera at index {CAMERA_INDEX}")

# Load YOLO model
print(f"[i] Loading YOLO model from {WEIGHTS}")
model = YOLO(WEIGHTS)

# Task Queue
task_queue = deque()
seen_objects = set()  # prevent duplicates

# Create window
win = "YOLO Live + Task Queue — ENTER = execute, q = quit"
cv2.namedWindow(win, cv2.WINDOW_NORMAL)

while True:
    ok, frame = cap.read()
    if not ok:
        print("⚠️ Failed to grab frame")
        continue

    # Run inference
    res = model(frame, conf=CONF, imgsz=IMGSZ, verbose=False)[0]

    for box in res.boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        cls = int(box.cls[0])
        label = model.names[cls].lower()

        # Decide action
        action = ""
        if label == "greenbox":
            action = "Move Left"
        elif label == "redbox":
            action = "Move Right"
        elif label == "xparking":
            action = "Stop"

        # Distance estimation
        pixel_height = y2 - y1
        if pixel_height > 0 and label in REAL_HEIGHTS:
            real_height = REAL_HEIGHTS[label]
            distance_cm = (real_height * FOCAL_LENGTH) / pixel_height
        else:
            distance_cm = -1

        # Add task only once
        if distance_cm > 0 and label not in seen_objects:
            task_queue.append((label, action, distance_cm))
            seen_objects.add(label)
            print(f"📌 Task added: {label} -> {action}")

        # Draw detection
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
        text = f"{label} ({distance_cm:.1f} cm)" if distance_cm > 0 else label
        cv2.putText(frame, text, (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    # Show Task Queue on screen
    y_offset = 40
    cv2.putText(frame, "Task Queue:", (20, y_offset),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

    for i, (lbl, act, dist) in enumerate(list(task_queue)[:5]):
        text = f"{i+1}. {lbl} -> {act} ({dist:.1f}cm)"
        cv2.putText(frame, text, (20, y_offset + (i+1)*30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)

    # Show frame
    cv2.imshow(win, frame)

    # Key controls
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):  # quit
        break
    elif key in [13, 10]:  # ENTER key (handle CR/LF)
        if task_queue:
            label, action, distance = task_queue.popleft()
            print(f"✅ Executed: {label} -> {action}, {distance:.2f} cm")
        else:
            print("ℹ️ No tasks in queue")

cap.release()
cv2.destroyAllWindows()