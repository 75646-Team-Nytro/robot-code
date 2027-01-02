from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask

START = (65, 143, 0)     # x, y (cm), facing north68, 200-59
END = (70, 142, 0)       # CHECK: see note below

# Set up.
prime_hub = PrimeHub()
WHEEL_DIAMETER = 62.4
WHEEL_TRACK = 144
PIVOT_RADIUS = WHEEL_TRACK / 2
FRONT_GEAR_RATIO = (36 / 28) * (12 / 20)
BACK_GEAR_RATIO = (36 / 28) 

left_wheel = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_wheel = Motor(Port.E, Direction.CLOCKWISE)
front_motor = Motor(Port.D, Direction.CLOCKWISE)
rear_motor = Motor(Port.C, Direction.CLOCKWISE)

drive_base = DriveBase(left_wheel, right_wheel, WHEEL_DIAMETER, WHEEL_TRACK)
left_color_sensor = ColorSensor(Port.B)
right_color_sensor = ColorSensor(Port.F)

# Code start.
drive_base.settings(straight_speed=100)  # Slower speed in mm/s (try 80 to 150)
await drive_base.straight(365)
drive_base.settings(straight_speed=100)  # Slower speed in mm/s (try 80 to 150)
await drive_base.straight(-150)
