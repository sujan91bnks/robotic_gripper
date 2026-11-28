
#include <Servo.h>

Servo servo;

char buffer[8];
int bufferIndex = 0;

void setup() {
    Serial.begin(115200);

    // Connect servo signal wire to Arduino pin 9
    servo.attach(9);

    // Initial position
    servo.write(0);
}

void loop() {

    while (Serial.available() > 0) {

        char c = Serial.read();

        // Semicolon indicates end of command
        if (c == ';') {

            buffer[bufferIndex] = '\0';

            int angle = atoi(buffer);

            if (angle >= 0 && angle <= 180) {

              int step = 1;

            while (currentAngle != angle) {

              if (currentAngle < angle) {
                currentAngle += step;
          }
          else {
            currentAngle -= step;
        }

        servo.write(currentAngle);

        delay(40);
}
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
}

