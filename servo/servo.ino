
#include <Servo.h>

Servo servo;

char buffer[8];
int bufferIndex = 0;

int currentAngle = 0;
int targetAngle = 0;

// 20 ms per degree ~= 50 deg/s => full 0-180 sweep in ~3.6 s
const unsigned long STEP_INTERVAL_MS = 20;
unsigned long lastStepTime = 0;

void setup() {
    Serial.begin(115200);

    // Connect servo signal wire to Arduino pin 9
    servo.attach(9);

    // Initial position
    servo.write(0);
}

void loop() {

    // Read serial commands without blocking
    while (Serial.available() > 0) {

        char c = Serial.read();

        // Semicolon indicates end of command
        if (c == ';') {

            buffer[bufferIndex] = '\0';

            int angle = atoi(buffer);

            if (angle >= 0 && angle <= 180) {
                targetAngle = angle;
            }

            bufferIndex = 0;
        }

        else if (bufferIndex < sizeof(buffer) - 1) {
            buffer[bufferIndex++] = c;
        }

        else {
            // Reset if command is too long
            bufferIndex = 0;
        }
    }

    // Move smoothly toward the target without blocking
    unsigned long now = millis();

    if (currentAngle != targetAngle && now - lastStepTime >= STEP_INTERVAL_MS) {

        if (currentAngle < targetAngle) {
            currentAngle++;
        }
        else {
            currentAngle--;
        }

        servo.write(currentAngle);
        lastStepTime = now;
    }
}
