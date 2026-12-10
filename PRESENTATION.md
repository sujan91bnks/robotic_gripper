# Hand-Gesture Controlled Robotic Gripper

A computer-vision powered servo arm

---

## The Problem

- Robotic grippers usually need **specialised controllers**, buttons, or apps.
- We already have a natural controller: **our hands**.
- Goal: open and close a gripper just by **showing fingers to a webcam**.

---

## The Idea

```
 Webcam  ->  Python (MediaPipe)  ->  Serial  ->  Arduino  ->  Servo
```

- **Python** detects the hand and counts fingers.
- **Arduino** receives an angle over serial.
- **Servo** opens or closes the gripper smoothly.

---

## How It Works — Python Side

- Capture frames with **OpenCV** from the webcam.
- Detect hand landmarks with **MediaPipe**.
- Count extended fingers:
  - 4+ fingers  -> `OPEN`  -> angle `0`
  - 0-1 fingers -> `CLOSED` -> angle `180`
- Send only the **angle** over serial (`"0;"` or `"180;"`).

---

## How It Works — Arduino Side

- Reads serial commands terminated by `;`.
- Parses the target angle with `atoi()`.
- Moves the servo **one degree at a time** towards the target.
- Non-blocking `millis()` loop keeps motion smooth (~50 deg/s).

---

## Demo Flow

1. Show an **open palm** -> gripper opens.
2. Make a **fist** -> gripper closes.
3. Hand landmarks are drawn live on screen.
4. Command is sent only when the gesture **changes** (efficient).

---

## Tech Stack

| Layer        | Tool                        |
|--------------|-----------------------------|
| Vision       | OpenCV + MediaPipe          |
| Logic        | Python                      |
| Hardware ctrl| Arduino (C++)               |
| Actuator     | Servo motor on pin 9        |
| Link         | Serial @ 115200 baud        |

---

## Challenges & Learnings

- **Left vs right hand** matters for thumb detection.
- **Debouncing** gestures prevents servo jitter.
- **Smooth motion** feels better than instant jumps.
- Keeping the serial protocol **tiny** (`angle;`) is reliable.

---

## What's Next

- Add **more gestures** (partial grip, rotate).
- Control a **multi-servo gripper** (finger + wrist).
- Use a **wireless link** (Bluetooth/Wi-Fi).
- Feed a **trained classifier** for custom poses.

---

## Thank You

**Questions?**

- Code: `hand_tracking.py` + `servo/servo.ino`
- Run: `python hand_tracking.py`
- Upload: `arduino-cli compile --upload -p <port> --fqbn arduino:avr:mega servo`
