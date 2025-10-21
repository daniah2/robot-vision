# 📘 Raspberry Pi 5 — YOLO + Camera Setup (with Challenges & Fixes)

This README documents how to set up a Raspberry Pi 5 with YOLO for live camera detection, the issues encountered along the way, and how to fix them.

---

## 🔹 1. Updating the Pi

Challenge: `sudo apt update` originally gave errors.
✅ Fix: After reconnecting the Pi to the internet and re-running:

```bash
sudo apt update && sudo apt upgrade -y
```

the system updated successfully.

---

## 🔹 2. Camera Issues (CSI Ribbon vs USB Webcam)

* Tried the official Pi Camera (IMX708).
* `dmesg` showed:

  ```
  imx708: failed to read chip id 708, with error -5
  ```
* Even after updates, **libcamera** wouldn’t work.

✅ Fix: Switched to a **USB webcam**, which is automatically supported (`/dev/video0`) and much easier to use.

---

## 🔹 3. Installing Dependencies

Installed required tools and libraries:

```bash
sudo apt install -y python3-pip python3-opencv ffmpeg python3-picamera2
pip install ultralytics typing_extensions
```

---

## 🔹 4. Testing the Camera

Challenge: Needed to confirm the webcam was working.
✅ Fix:

```bash
ls /dev/video*
ffplay /dev/video0
```

Confirmed that `/dev/video0` existed.

Also tested with Python:

```python
import cv2
cap = cv2.VideoCapture(0)
ret, frame = cap.read()
cv2.imwrite("test.jpg", frame)
cap.release()
```

This created `test.jpg`, proving the webcam worked.

---

## 🔹 5. Running YOLO on Live Video

Initial issues:

* **`ModuleNotFoundError: ultralytics`** → fixed by installing in venv (`pip install ultralytics`).
* **`ValueError: numpy dtype size changed`** → caused by pip numpy conflicting with system numpy.
  ✅ Fixed by uninstalling pip’s numpy/simplejpeg and using system builds:

  ```bash
  pip uninstall -y numpy simplejpeg
  sudo apt install -y python3-numpy python3-simplejpeg
  ```

Working script (`live_window.py`):

```python
import cv2, os
from ultralytics import YOLO

WEIGHTS = "/home/joud/Downloads/weights.pt"
assert os.path.exists(WEIGHTS), f"Missing {WEIGHTS}"

model = YOLO(WEIGHTS)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    raise SystemExit("❌ Cannot open camera")

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter("yolo_output.mp4", fourcc, 20.0, (640,480))

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    res = model(frame, conf=0.25, imgsz=640, verbose=False)[0]
    annotated = res.plot()

    out.write(annotated)   # record detections
    cv2.imshow("YOLO Live", annotated)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
out.release()
cv2.destroyAllWindows()
```

---

## 🔹 6. Display & Qt Errors

Challenges:

* Running `cv2.imshow` over SSH caused:

  ```
  qt.qpa.xcb: could not connect to display
  ```
* Even with `xvfb-run`, no window appeared.

✅ Fix:

* If using SSH but want window on Pi screen → run with:

  ```bash
  DISPLAY=:0 python live_window.py
  ```
* If running without GUI → remove `cv2.imshow` and only save frames.

---

## 🔹 7. Screen Recording

Challenge: Tried recording desktop with:

```bash
ffmpeg -f x11grab -framerate 25 -video_size 1920x1080 -i :0.0 out.mp4
```

but got a **black screen**.

Cause: Pi OS Bookworm defaults to **Wayland**, but `x11grab` only works on **X11**.

✅ Fix options:

1. Switch to X11 in `raspi-config` → Advanced Options → Wayland/Legacy → choose **Legacy X11** → reboot.
2. OR record detections directly in Python with `cv2.VideoWriter` (saves as `yolo_output.mp4` while running).

---

## 🔹 8. SSH Access

Challenges:

* Couldn’t SSH at first (`timeout`, `permission denied (publickey)`).
  ✅ Fix: Enabled SSH on the Pi, then used:

```powershell
ssh joud@<pi_ip>
```

Password = the one set on the Pi itself.

---

## 🔹 9. Shutdown & Reboot

To safely turn off the Pi:

```bash
sudo poweroff
```

To reboot:

```bash
sudo reboot
```

---

## ✅ Final Workflow

1. Update system.
2. Use USB webcam (`/dev/video0`).
3. Install Python + OpenCV + ultralytics.
4. Test webcam with `ffplay` or Python.
5. Run YOLO live with `live_window.py`.
6. Save detections to `yolo_output.mp4`.
7. If needed, switch Pi to X11 to record full desktop with `ffmpeg`.
8. Shut down with `sudo poweroff`.

---

⚡ This README captures **all challenges you faced** and the **solutions** that worked.
