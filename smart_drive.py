from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Port, Direction, Axis, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait
from umath import sin, cos, atan2, sqrt, radians, degrees


# =====================================================================
#  ROBOT CONFIGURATIONS  -- edit these, not the classes
#  The SPIKE Prime hub has 6 ports (A-F). Each port can be used once.
#
#  gears: [motor gear teeth, output gear teeth]
#     None                  -> direct drive (1:1)
#     [12, 36]              -> 3:1 reduction (arm turns 1/3 as far)
#     [[12, 36], [20, 40]]  -> gear train, 6:1 total
# =====================================================================

# One attachment motor on the front, one on the back.
ROBOT_FRONT_BACK = {
    "drive": {"left": Port.A, "right": Port.B,
              "wheel_diameter": 56, "axle_track": 112},
    "colors": {"left_color": Port.C, "right_color": Port.D},
    "attachments": {
        "front": {"port": Port.E, "gears": [12, 36]},
        "back":  {"port": Port.F, "gears": None},
    },
}

# Two attachment motors, both on the front (left side and right side).
ROBOT_LEFT_RIGHT = {
    "drive": {"left": Port.A, "right": Port.B,
              "wheel_diameter": 56, "axle_track": 112},
    "colors": {"left_color": Port.C, "right_color": Port.D},
    "attachments": {
        "left":  {"port": Port.E, "gears": None},
        "right": {"port": Port.F, "gears": None,
                  "direction": Direction.COUNTERCLOCKWISE},
    },
}

# Which team uses which robot. The hub NAME must contain the team word
# (not case sensitive), e.g. "MEEP-1" or "Nytro Bot". Swap if needed.
TEAM_CONFIGS = {
    "meep":  ROBOT_FRONT_BACK,
    "nytro": ROBOT_LEFT_RIGHT,
}


# =====================================================================
#  Gear helper
# =====================================================================

def gear_ratio(gears):
    """Turn a gears list into one number: motor degrees per output degree."""
    if not gears:
        return 1
    if isinstance(gears[0], int):     # single pair like [12, 36]
        gears = [gears]
    ratio = 1
    for motor_teeth, output_teeth in gears:
        ratio *= output_teeth / motor_teeth
    return ratio


# =====================================================================
#  Attachment: one motor + a gear ratio you can change any time
# =====================================================================

class Attachment:
    """All angles and speeds are for the OUTPUT (the arm), not the motor."""

    def __init__(self, port, gears=None, direction=Direction.CLOCKWISE):
        self.motor = Motor(port, direction)
        self.set_gears(gears)

    def set_gears(self, gears):
        """Change gearing, e.g. after swapping an attachment.
        Call reset_angle() or home() afterward so 0 means the right spot."""
        self.gears = gears
        self.ratio = gear_ratio(gears)

    # --- reading ---
    def angle(self):
        return self.motor.angle() / self.ratio

    def done(self):
        return self.motor.done()

    # --- zeroing ---
    def reset_angle(self, angle=0):
        self.motor.reset_angle(angle * self.ratio)

    def home(self, speed=-200, duty_limit=40):
        """Push gently into the hard stop, then call that 0."""
        self.motor.run_until_stalled(speed * self.ratio, Stop.COAST, duty_limit)
        self.reset_angle(0)

    # --- moving (closed loop, gear-corrected) ---
    def run_to(self, angle, speed=300, wait=True):
        """Go to an absolute arm angle."""
        self.motor.run_target(speed * self.ratio, angle * self.ratio,
                              Stop.HOLD, wait)

    def run_by(self, angle, speed=300, wait=True):
        """Move the arm by an amount from where it is now."""
        self.motor.run_angle(speed * self.ratio, angle * self.ratio,
                             Stop.HOLD, wait)

    def run(self, speed):
        """Spin the arm at a speed (deg/s at the output) until stopped."""
        self.motor.run(speed * self.ratio)

    # --- open loop / stopping (gears don't matter here) ---
    def dc(self, duty):
        self.motor.dc(duty)

    def stop(self):
        self.motor.stop()

    def hold(self):
        self.motor.hold()


# =====================================================================
#  Robot: DriveBase + position tracking + attachments + color sensors
# =====================================================================

class Robot(DriveBase):
    """Map frame (FLL BioGlow): (0,0) = southeast corner, +x WEST, +y NORTH,
    millimeters. Heading 0 = north, positive = clockwise (90 = east)."""

    def __init__(self, config=None, x=90, y=90, heading=0):
        # --- hub ---
        self.hub = PrimeHub(top_side=Axis.Z, front_side=Axis.X)
        self.name = self._hub_name()

        # --- pick the configuration from the hub name if none was given ---
        self.team = None
        if config is None:
            for team, team_config in TEAM_CONFIGS.items():
                if team in self.name.lower():
                    self.team = team
                    config = team_config
                    break
            if config is None:
                raise ValueError("Hub '" + self.name +
                                 "' doesn't match a team in TEAM_CONFIGS")
        self._check_ports(config)

        # --- drivebase ---
        drive = config["drive"]
        self.left_motor = Motor(drive["left"], Direction.COUNTERCLOCKWISE)
        self.right_motor = Motor(drive["right"])
        super().__init__(self.left_motor, self.right_motor,
                         drive["wheel_diameter"], drive["axle_track"])
        self.use_gyro(True)

        # --- color sensors: robot.left_color, robot.right_color, ... ---
        self.colors = {}
        for name, port in config.get("colors", {}).items():
            sensor = ColorSensor(port)
            self.colors[name] = sensor
            self._add(name, sensor)

        # --- attachments: robot.front, robot.back, robot.left, ... ---
        self.tools = {}
        for name, spec in config.get("attachments", {}).items():
            tool = Attachment(spec["port"], spec.get("gears"),
                              spec.get("direction", Direction.CLOCKWISE))
            self.tools[name] = tool
            self._add(name, tool)

        # --- position tracking ---
        self.x = x
        self.y = y
        self.hub.imu.reset_heading(heading)
        self._last_distance = self.distance()

    # ---------- setup helpers ----------

    def _hub_name(self):
        try:
            return self.hub.system.info()["name"]   # firmware 3.6 and newer
        except AttributeError:
            return self.hub.system.name()           # older firmware

    def _add(self, name, thing):
        if hasattr(self, name):
            raise ValueError("Name '" + name + "' is already used by Robot")
        setattr(self, name, thing)

    @staticmethod
    def _check_ports(config):
        used = [config["drive"]["left"], config["drive"]["right"]]
        used += list(config.get("colors", {}).values())
        used += [s["port"] for s in config.get("attachments", {}).values()]
        if len(used) > 6:
            raise ValueError("Config uses " + str(len(used)) +
                             " ports; the hub only has 6")
        for i in range(len(used)):
            for j in range(i + 1, len(used)):
                if used[i] == used[j]:
                    raise ValueError("Port used twice: " + str(used[i]))

    # ---------- attachment conveniences ----------

    def set_gears(self, name, gears):
        """robot.set_gears("front", [12, 36])"""
        self.tools[name].set_gears(gears)

    def reset_tools(self):
        """Arms in their start spots: call that 0 for all of them."""
        for tool in self.tools.values():
            tool.reset_angle(0)

    def wait_for_tools(self):
        """Wait until every arm has finished moving."""
        while not all(tool.done() for tool in self.tools.values()):
            wait(10)

    # ---------- position ----------

    def heading(self):
        return self.hub.imu.heading()

    def position(self):
        return (round(self.x), round(self.y), round(self.heading()))

    def set_position(self, x, y, heading):
        """Re-zero, e.g. after squaring up against a wall."""
        self.x = x
        self.y = y
        self.hub.imu.reset_heading(heading)
        self._last_distance = self.distance()

    def update(self):
        """Add up the movement since the last call. Automatic for
        straight/turn/curve; call it yourself in drive() loops."""
        d = self.distance()
        moved = d - self._last_distance
        self._last_distance = d
        h = radians(self.heading())
        self.x += -moved * sin(h)
        self.y += moved * cos(h)

    def _track_until_done(self):
        while not self.done():
            self.update()
            wait(10)
        self.update()

    # ---------- tracked drive moves ----------

    def straight(self, distance, then=Stop.HOLD, wait=True):
        self.update()
        super().straight(distance, then, False)
        if wait:
            self._track_until_done()

    def turn(self, angle, then=Stop.HOLD, wait=True):
        self.update()
        super().turn(angle, then, False)
        if wait:
            self._track_until_done()

    def curve(self, radius, angle, then=Stop.HOLD, wait=True):
        self.update()
        super().curve(radius, angle, then, False)
        if wait:
            self._track_until_done()

    def turn_to(self, target_heading):
        error = (target_heading - self.heading() + 180) % 360 - 180
        self.turn(error)

    def drive_to(self, x, y):
        dx = x - self.x
        dy = y - self.y
        distance = sqrt(dx * dx + dy * dy)
        if distance < 1:
            return
        self.turn_to(degrees(atan2(-dx, dy)))
        self.straight(distance)


# ===================== example program =====================

robot = Robot(x=90, y=90, heading=0)   # picks MEEP or Nytro from hub name
# robot = Robot(ROBOT_LEFT_RIGHT)       # or force a configuration
print("Hub:", robot.name, " Team:", robot.team)

robot.settings(straight_speed=300)
robot.reset_tools()

# Attachments by name, angles at the arm
if robot.team == "meep":
    robot.front.run_to(90)              # motor turns 270 deg (3:1)
    robot.back.run_by(-45)

    # Swapped in a different front attachment with 5:1 gearing?
    robot.set_gears("front", [[12, 36], [24, 40]])
    robot.front.reset_angle(0)
else:
    robot.left.run_to(90)
    robot.right.run_to(90)

# Move every arm back to 0 while driving
for tool in robot.tools.values():
    tool.run_to(0, wait=False)
robot.straight(300)
robot.wait_for_tools()
print(robot.position())

# Color sensors by name
print(robot.left_color.reflection(), robot.right_color.color())

# Drive until the left sensor sees a dark line
robot.drive(150, 0)
while robot.left_color.reflection() > 30:
    robot.update()
    wait(10)
robot.stop()
print(robot.position())
