# nytro_robot.py
# The Nytro robot: its motors, attachments, color sensors, and where it is.
# Coach-provided. Students USE this file; they don't need to change it.
#
# MAP (BioGlow, blue launch version)
#   (0, 0) = blue launch corner.  x = cm NORTH,  y = cm WEST.
#   Heading: 0 = north, 90 = east, 180 = south, 270 = west (225 = southwest)
#   Locations are (x, y, heading) in cm.  robot.straight() is in mm.

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Port, Direction, Stop, Color
from pybricks.robotics import DriveBase
from pybricks.tools import wait
from umath import atan2, sqrt, degrees, radians, sin, cos

# ---------------- hardware (fixed) ----------------
LEFT_WHEEL_PORT = Port.A
RIGHT_WHEEL_PORT = Port.E
FRONT_MOTOR_PORT = Port.D
REAR_MOTOR_PORT = Port.C
LEFT_COLOR_PORT = Port.B
RIGHT_COLOR_PORT = Port.F

WHEEL_DIAMETER = 87.21   # mm, measured by validation_wheel_diameter (Dec 15)
WHEEL_TRACK = 144.6      # mm, measured by validation_wheel_track (Dec 15)

# ---------------- battery (millivolts) ----------------
BATTERY_FULL = 7000
BATTERY_NOMINAL = 6800 
BATTERY_LOW = 6400
BATTERY_CRITICAL = 6000

# ---------------- attachments (ATTACHMENT degrees) ----------------
ATTACHMENT_UP = 135   # "as high as possible" -- tune on the robot
HOME_SPEED = -50     # attachment deg/s toward the ground (flip sign if it goes UP), default -150
HOME_POWER = 35       # % power limit, so it pushes gently into the ground, default t 40

# ---------------- driving ----------------
TURN_RATE = 100           # degrees per second (Pybricks default: 201)
TURN_ACCELERATION = 400   # degrees per second squared (Pybricks default: 905)
                          # slower turns overshoot less. set_speed() and go_to
                          # always come back to these.
BACKUP_ANGLE = 90     # drive_to(..., allow_backward=True) backs up when the
                      # target is more than this many degrees off the nose

# The hub name must contain "nytro", e.g. "Nytro-1"
CHECK_HUB_NAME = False


class Attachment:
    """One attachment motor. Angles and speeds are ATTACHMENT degrees,
    using the gear ratio (motor degrees per attachment degree).
    Use attachment.motor for plain motor degrees."""

    def __init__(self, port, ratio):
        self.motor = Motor(port, Direction.CLOCKWISE)
        self.ratio = ratio

    def set_ratio(self, ratio):
        self.ratio = ratio

    def angle(self):
        return self.motor.angle() / self.ratio

    def reset_angle(self, angle=0):
        self.motor.reset_angle(angle * self.ratio)

    def run_to(self, angle, speed=300):
        """Go to an attachment angle. Use with await."""
        return self.motor.run_target(speed * self.ratio, angle * self.ratio)

    def run_by(self, angle, speed=300):
        """Move the attachment by an amount. Use with await."""
        return self.motor.run_angle(speed * self.ratio, angle * self.ratio)

    async def home(self):
        """Lower the attachment until it touches the ground, and call that 0.
        Use with await."""
        await self.motor.run_until_stalled(HOME_SPEED * self.ratio,
                                           Stop.COAST, HOME_POWER)
        self.reset_angle(0)
        print("Attachment zeroed")
        print(HOME_SPEED, "Speed")
        print(HOME_POWER, "Power")

    def raise_up(self, speed=300):
        """Raise the attachment to ATTACHMENT_UP (as high as it should go). Use with await."""
        return self.run_to(ATTACHMENT_UP, speed)


class Robot(DriveBase):

    BASIC_GEAR_RATIO = (36 / 28) * (20 / 12)
    CUSTOM_GEAR_RATIO = (36 / 28) * (28 / 12)

    def __init__(self):
        self.hub = PrimeHub()
        self.name = self.hub.system.info()["name"]
        if CHECK_HUB_NAME and "nytro" not in self.name.lower():
            raise ValueError("This is Nytro code, but the hub is " + self.name)

        self.left_wheel = Motor(LEFT_WHEEL_PORT, Direction.COUNTERCLOCKWISE)
        self.right_wheel = Motor(RIGHT_WHEEL_PORT, Direction.CLOCKWISE)
        super().__init__(self.left_wheel, self.right_wheel,
                         WHEEL_DIAMETER, WHEEL_TRACK)
        self.use_gyro(True)
        self.settings(turn_rate=TURN_RATE, turn_acceleration=TURN_ACCELERATION)
        self.normal_settings = self.settings()   # "normal" = these, for set_speed()

        self.front_attachment = Attachment(FRONT_MOTOR_PORT, self.BASIC_GEAR_RATIO)
        self.rear_attachment = Attachment(REAR_MOTOR_PORT, self.BASIC_GEAR_RATIO)

        self.left_color_sensor = ColorSensor(LEFT_COLOR_PORT)
        self.right_color_sensor = ColorSensor(RIGHT_COLOR_PORT)

        self.location = (0, 0, 0)
        self.status()

    # ---------------- where am I? ----------------
    # robot.location is the point MIDWAY BETWEEN THE TWO DRIVE WHEELS
    # (the rear axle), not the middle of the robot. Measure every START,
    # END and waypoint to that point. Turning in place spins around it.

    def start_at(self, location):
        """Robot is placed here by hand (jig, wall, or test spot).
        Sets the location AND resets the gyro to its heading.
        Waits until the robot is sitting still first (light blinks orange).
        Does NOT touch the attachments: see zero_attachments() and home()."""
        self.wait_until_still()
        self.location = location
        self.reset(0, location[2])              # drive base heading
        self.hub.imu.reset_heading(location[2]) # gyro heading

    def zero_attachments(self, front=True, rear=True):
        """Make the attachment's current position its 0.
        front, rear: True = zero that attachment (the default), False = leave it.
          robot.zero_attachments()             # both
          robot.zero_attachments(True, False)  # front only
          robot.zero_attachments(False, True)  # rear only
        (To find 0 by lowering an attachment to the ground: home().)"""
        if front:
            self.front_attachment.reset_angle(0)
        if rear:
            self.rear_attachment.reset_angle(0)

    def wait_until_still(self, max_ms=3000):
        """Wait until the gyro says the robot is not moving.
        Blinks the light orange while waiting. Gives up after max_ms."""
        waited = 0
        if not self.hub.imu.stationary():
            print("Robot is moving -- waiting for it to sit still...")
            self.hub.light.blink(Color.ORANGE, [100, 100])
        while not self.hub.imu.stationary() and waited < max_ms:
            wait(10)
            waited += 10
        if waited >= max_ms:
            print("WARNING: robot never sat still. Heading may be off.")
        wait(200)                       # settle after the button press
        self.hub.light.on(self.battery_color)

    def heading(self):
        """Which way the gyro says the robot is facing."""
        return self.hub.imu.heading()

    # ---------------- speed ----------------

    def set_speed(self, percent):
        """100 = normal speed. 33 = one third. Also puts back the
        normal acceleration and turn settings."""
        speed, accel, turn_rate, turn_accel = self.normal_settings
        self.settings(speed * percent / 100, accel, turn_rate, turn_accel)

    # ---------------- driving on the map ----------------
    # Pybricks' map: X = the way the robot faced at heading 0 (north),
    # Y = 90 degrees to its left (west). That is exactly our map.

    async def turn_to(self, heading):
        """Turn in place to face a heading (0 = north), the short way."""
        now = self.heading()
        target = now + (heading - now + 180) % 360 - 180   # short way round
        await self.turn(target, absolute=True)
        self.location = (self.location[0], self.location[1], heading % 360)

    async def face(self, x, y):
        """Turn in place to face the spot (x, y)."""
        dx = x - self.location[0]          # cm north
        dy = y - self.location[1]          # cm west
        await self.turn_to(degrees(atan2(-dy, dx)))

    async def drive_to(self, x, y, allow_backward=False):
        """Drive to the spot (x, y).
        allow_backward=False (normal): face (x, y), drive forward (move_by).
        allow_backward=True: if (x, y) is more than BACKUP_ANGLE degrees
        off the nose, point the REAR at it and back up instead -- a
        smaller turn. Prints a line in the console when it backs up."""
        dx = x - self.location[0]          # cm north
        dy = y - self.location[1]          # cm west
        distance_cm = sqrt(dx * dx + dy * dy)
        if distance_cm < 0.5:
            return

        target = degrees(atan2(-dy, dx))                   # heading to (x, y)
        off_nose = (target - self.heading() + 180) % 360 - 180

        if allow_backward and abs(off_nose) > BACKUP_ANGLE:
            print("Backing up to ({:.1f}, {:.1f})".format(x, y))
            await self.turn_to(target + 180)               # rear faces (x, y)
            await self.straight(-distance_cm * 10)         # cm -> mm
        else:
            await self.move_by(dx * 10, dy * 10)           # cm -> mm
        self.location = (x, y, self.heading() % 360)

        # Backup, if move_by ever misbehaves -- the old way:
        #   await self.face(x, y)
        #   await self.straight(distance_cm * 10)

    async def move(self, north, west, allow_backward=False):
        """Move BY an amount from where the robot is now (cm), like
        Pybricks move_by but in cm and it keeps robot.location up to date.
        Minus north = south, minus west = east.
          await robot.move(12, -13)    # 12 cm north, 13 cm east"""
        await self.drive_to(self.location[0] + north,
                            self.location[1] + west, allow_backward)

    # ---------------- tracked moves ----------------
    # straight() and arc() move the robot like normal, then update
    # robot.location from how far the wheels went and the gyro.
    # This is a MEASUREMENT: if the robot pushes a model and the wheels
    # slip, it will be off. The run file still sets the mission's END.

    async def straight(self, distance, then=Stop.HOLD):
        """Drive straight (mm). Minus = backward. Updates robot.location."""
        start = self.distance()
        before = self.heading()
        await super().straight(distance, then)
        self._after_move(self.distance() - start, before, self.heading())

    async def arc(self, radius, angle=None, distance=None, then=Stop.HOLD):
        """Drive along a circle (Pybricks arc). Updates robot.location."""
        start = self.distance()
        before = self.heading()
        await super().arc(radius, angle, distance, then)
        self._after_move(self.distance() - start, before, self.heading())

    def _after_move(self, moved_mm, before, after):
        """Move robot.location by the distance the wheels went.
        For a curve, use the straight line (chord) between start and end."""
        turned = radians(after - before)
        if abs(turned) > 0.001:
            moved_mm = moved_mm * sin(turned / 2) / (turned / 2)
        h = radians((before + after) / 2)        # middle heading
        x = self.location[0] + moved_mm / 10 * cos(h)    # cm north
        y = self.location[1] - moved_mm / 10 * sin(h)    # cm west
        self.location = (x, y, after % 360)

    # ---------------- pivots ----------------
    # A pivot keeps one wheel still and swings the robot around it.
    # The axle midpoint moves on a circle, so the location is updated here.

    async def pivot_left(self, angle, speed=200):
        """Swing LEFT by angle degrees around the LEFT wheel.
        A minus angle swings back the other way (right wheel backward)."""
        before = self.heading()
        target = before - angle
        self.stop()
        self.left_wheel.hold()
        self.right_wheel.run(speed if angle > 0 else -speed)
        while (self.heading() > target) if angle > 0 else (self.heading() < target):
            await wait(5)
        self.right_wheel.hold()
        self._after_pivot(before, self.heading(), +1)

    async def pivot_right(self, angle, speed=200):
        """Swing RIGHT by angle degrees around the RIGHT wheel.
        A minus angle swings back the other way (left wheel backward)."""
        before = self.heading()
        target = before + angle
        self.stop()
        self.right_wheel.hold()
        self.left_wheel.run(speed if angle > 0 else -speed)
        while (self.heading() < target) if angle > 0 else (self.heading() > target):
            await wait(5)
        self.left_wheel.hold()
        self._after_pivot(before, self.heading(), -1)

    def _after_pivot(self, before, after, side):
        """Move robot.location around the still wheel.
        side = +1 for the left wheel, -1 for the right wheel."""
        r = WHEEL_TRACK / 20               # half the track, in cm
        h0, h1 = radians(before), radians(after)
        # "left of the robot" on our map is (sin h, cos h)
        x = self.location[0] + side * r * (sin(h0) - sin(h1))
        y = self.location[1] + side * r * (cos(h0) - cos(h1))
        self.location = (x, y, after % 360)

    # ---------------- battery ----------------

    def status(self):
        mv = self.hub.battery.voltage()
        volts = "{:.2f} V".format(mv / 1000)
        print("*************************************")
        print("NYTRO:", self.name)
        if mv >= BATTERY_FULL:
            print("Battery: ", volts, "- Fully charged")
            self.battery_color = Color.GREEN
        elif mv >= BATTERY_NOMINAL:
            print("Battery: ", volts, "- Nominal")
            self.battery_color = Color.GREEN
        elif mv >= BATTERY_LOW:
            print("Battery: ", volts, "- Low")
            self.battery_color = Color.YELLOW
        elif mv >= BATTERY_CRITICAL:
            print("Battery: ", volts, "!!CRITICAL!! Stop and charge battery")
            self.battery_color = Color.RED
        else:
            print("Battery: ", volts, "!!WARNING!! !!WARNING!! STOP AND CHARGE BATTERY")
            print("Battery: WARNING - charge NOW, robot may not work right", volts)
            self.battery_color = Color.RED
            self.hub.speaker.beep(1000, 500)
        print("*************************************")
        self.hub.light.on(self.battery_color)
print("**nytro_robot class has been imported**")