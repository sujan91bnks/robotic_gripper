
import cv2
import mediapipe as mp
import serial
import time

# Connect to Arduino
arduino = serial.Serial(
    port='/dev/cu.usbmodem101',
    baudrate=115200,
    timeout=1
)

time.sleep(2)

# Initialize MediaPipe
mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils


def count_fingers(hand):

    # Fingertip landmarks
    finger_tips = [8, 12, 16, 20]

    count = 0

    # Check four fingers
    for tip_id in finger_tips:

        tip = hand.landmark[tip_id]
        pip = hand.landmark[tip_id - 2]

        if tip.y < pip.y:
            count += 1

    # Check thumb (right-hand assumption)
    thumb_tip = hand.landmark[4]
    thumb_ip = hand.landmark[3]

    if thumb_tip.x < thumb_ip.x:
        count += 1

    return count


# Open webcam
cap = cv2.VideoCapture(0)

last_command = None

try:

    while True:

        success, frame = cap.read()

        if not success:
            break

        # Mirror camera
        frame = cv2.flip(frame, 1)

        # Convert image to RGB
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Detect hand
        results = hands.process(rgb)

        if results.multi_hand_landmarks:

            hand = results.multi_hand_landmarks[0]

            # Draw hand landmarks
            mp_draw.draw_landmarks(
                frame,
                hand,
                mp_hands.HAND_CONNECTIONS
            )

            # Count fingers
            finger_count = count_fingers(hand)

            # Determine gesture
            if finger_count >= 4:

                command = "OPEN"
                angle = 0

            elif finger_count <= 1:

                command = "CLOSED"
                angle = 180

            else:

                command = "PARTIAL"
                angle = None

            # Send command only when gesture changes
            if angle is not None and command != last_command:

                message = f"{angle};"

                arduino.write(message.encode("utf-8"))

                last_command = command

            # Display information
            cv2.putText(
                frame,
                f"Fingers: {finger_count} | {command}",
                (10, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

        cv2.imshow("Hand Gesture Servo Control", frame)

        # Press q to exit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:

    cap.release()
    hands.close()
    arduino.close()
    cv2.destroyAllWindows()

