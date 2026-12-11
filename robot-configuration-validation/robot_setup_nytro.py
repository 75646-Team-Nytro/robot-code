# File Name: robot_setup_nytro
from pybricks.hubs import PrimeHub
from pybricks.parameters import Direction, Port, Stop, Color
from pybricks.pupdevices import ColorSensor
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.tools import multitask, run_task, wait, StopWatch
from umath import pi

# Set up.
prime_hub = PrimeHub()
left_wheel = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_wheel = Motor(Port.E, Direction.CLOCKWISE)
front_motor = Motor(Port.D, Direction.CLOCKWISE)
rear_motor = Motor(Port.C, Direction.CLOCKWISE)
left_color_sensor = ColorSensor(Port.B)
right_color_sensor = ColorSensor(Port.F)
WHEEL_DIAMETER = 85.5 #Entered as millimeters
WHEEL_TRACK = 141.57   # Entered as milimeters
PIVOT_RADIUS = WHEEL_TRACK / 2
LEFT_PIVOT = WHEEL_TRACK / -2
RIGHT_PIVOT = WHEEL_TRACK / 2
BASIC_GEAR_RATIO = (36 / 28) * (20 / 12)
# Nyto does has not identified any specialized gear ratios
drive_base = DriveBase(left_wheel, right_wheel, WHEEL_DIAMETER, WHEEL_TRACK)
print("This is a Nytro robot")
print("Connected to: ",  prime_hub.system.info()["name"])

# NTX STEM function:  Center button turns green when the gyro is ready to use.
def wait_for_gyro(timeout_ms=10000, min_red_ms=500):
    prime_hub.light.on(Color.RED)          # red = hands off
    timer = StopWatch()
    while not prime_hub.imu.ready() or timer.time() < min_red_ms:
        if timer.time() > timeout_ms:
            print("WARNING: gyro not ready - is the robot sitting still?")
            break
        wait(50)
    prime_hub.imu.reset_heading(0)
    prime_hub.light.on(Color.GREEN)        # green = good to go


