#check the dependencies and install them if not in the core wd

import cv2
from gpiozero import Motor, Servo
from time import sleep
from simple_pid import PID

# wire the motors accordingly
motor_left = Motor(forward=5, backward=6)
motor_right = Motor(forward=13, backward=19)
drop_servo = Servo(17)

# refer to the cameraTest code to find out the camera frame dimension in width
FRAME_WIDTH = 640
#the midline of the frame is taken as the setpoint
CENTER_X = FRAME_WIDTH // 2


# PID setup
pid = PID(Kp=0.005, Ki=0, Kd=0.001, setpoint=0)
pid.output_limits = (-1, 1)  # Full left to full right

# Threshold for considering aligned
ALIGNMENT_THRESHOLD = 30  # pixels

def control_motors(output):
    if abs(output) < 0.1:
        motor_left.stop()
        motor_right.stop()
    elif output > 0:
        # Rotate right
        motor_left.forward(speed=output)
        motor_right.backward(speed=output)
    else:
        # Rotate left
        motor_left.backward(speed=-output)
        motor_right.forward(speed=-output)

def drop_ball():
    print("Dropping ball...")
    drop_servo.value = 0.5
    sleep(0.5)
    drop_servo.value = -0.5
    sleep(0.5)

# Simulated loop - replace with actual x from image. the coordinates of the ball are detected from the houghtransform
def align_and_fire(x):
    error = x - CENTER_X
    print(f"Error: {error}")

    if abs(error) < ALIGNMENT_THRESHOLD:
        print("Aligned. Firing...")
        motor_left.stop()
        motor_right.stop()
        drop_ball()
    else:
        pid_output = pid(error)
        print(f"PID Output: {pid_output}")
        control_motors(pid_output)

# Example: detected marble at x=500
#align_and_fire(500)



#note: put all of this inside a while for continuous ball hitting