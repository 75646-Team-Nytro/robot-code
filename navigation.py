# navigation.py  (owned by the Lead Programmer)
# go_to = the GPS. Plus helpers for finding and following the black line.

from pybricks.tools import wait

# ---------------- go_to ----------------
# The mat, in cm from the blue corner. Stops are the DRIVE-AXLE MIDPOINT,
# so each stop must stay WALL_MARGIN away from every wall: the back of
# the robot is 9 cm behind the axle, so a stop closer than that would put
# the robot inside a wall.
MAP_X_MAX = 114     # cm north (south wall to north wall)
MAP_Y_MAX = 200     # cm west  (east end of the mat to west end of the mat)
WALL_MARGIN = 8.5     # cm from the axle to the back of the robot
HOME_STRIP = 17     # cm of bare table east and west of the mat (MEASURE)
                    # rulebook: about 171 mm. Used only with allow_home_strips.


def check_stops(stops, allow_home_strips=False):
    """Stop the program with a clear message if any stop is too close to
    a wall or off the mat. go_to() calls this BEFORE the robot moves.
    Normal limits:   x from 9 to 105,  y from 9 to 191.
    allow_home_strips=True also allows the bare table at the east and
    west ends (y from -8 to 208), for a mission reached through home."""
    x_min = WALL_MARGIN
    x_max = MAP_X_MAX - WALL_MARGIN
    y_min = WALL_MARGIN
    y_max = MAP_Y_MAX - WALL_MARGIN
    if allow_home_strips:
        y_min = WALL_MARGIN - HOME_STRIP
        y_max = MAP_Y_MAX + HOME_STRIP - WALL_MARGIN
    for number, stop in enumerate(stops, 1):
        x, y = stop[0], stop[1]
        problems = []
        if x < x_min:
            problems.append("x is less than " + str(x_min))
        if x > x_max:
            problems.append("x is more than " + str(x_max))
        if y < y_min:
            problems.append("y is less than " + str(y_min))
        if y > y_max:
            problems.append("y is more than " + str(y_max))
        if problems:
            message = ("go_to stop " + str(number) + " " + str(stop) +
                       " is too close to a wall or off the mat: " +
                       ", ".join(problems))
            print("ERROR:", message)
            raise ValueError(message)


async def go_to(robot, stops, allow_backward=False, allow_home_strips=False):
    """Drive through a list of stops.
    Waypoints are (x, y). The LAST stop may be (x, y, heading):
    if it has a heading, turn in place to face it when we arrive.
    allow_backward=True: the robot may back up to a stop that is behind
    it, instead of turning around (see robot.drive_to).
    allow_home_strips=True: stops may be on the bare table east and west
    of the mat (see check_stops).
    One place without brackets also works: go_to(robot, mission_05.START)"""
    if isinstance(stops[0], (int, float)):  # one place, not a list of places
        stops = [stops]
    check_stops(stops, allow_home_strips)   # every stop safe? (before moving)
    robot.set_speed(100)                    # undo any mission speed changes
    for stop in stops:
        await robot.drive_to(stop[0], stop[1], allow_backward)
    last = stops[-1]
    if len(last) == 3:
        await robot.turn_to(last[2])


# ---------------- black line ----------------
# Reflection: about 10-20 on black, 90-100 on white. Measure on YOUR mat!
BLACK = 20
WHITE = 90
EDGE = (BLACK + WHITE) / 2     # follow the edge: half black, half white
GAIN = 1.5                     # how hard to steer. Too wiggly? lower it.


async def find_line(robot, toward, max_cm=100, speed=150):
    """Face the spot 'toward' (x, y), then drive until either
    color sensor sees black. Stops after max_cm if no line is found."""
    await robot.face(toward[0], toward[1])
    start = robot.distance()
    robot.drive(speed, 0)
    while robot.distance() - start < max_cm * 10:
        if robot.left_color_sensor.reflection() < BLACK:
            break
        if robot.right_color_sensor.reflection() < BLACK:
            break
        await wait(10)
    robot.stop()


async def follow_line_until_turn(robot, sensor, turn_degrees=20,
                                 max_cm=80, speed=120, side=1):
    """Follow the line's edge with one color sensor. Stop when the robot
    has turned more than turn_degrees (the line bent) or after max_cm.
    side = 1 or -1: which edge of the line. If the robot spins away
    from the line, change side."""
    start_heading = robot.heading()
    start = robot.distance()
    while abs(robot.heading() - start_heading) < turn_degrees:
        if robot.distance() - start > max_cm * 10:
            break
        error = sensor.reflection() - EDGE
        robot.drive(speed, side * GAIN * error)
        await wait(10)
    robot.stop()


# ---------------- location check ----------------
XY_TOLERANCE = 1.0        # cm
HEADING_TOLERANCE = 3.0   # degrees


def check_location(robot, expected, label):
    """Compare where the robot thinks it is with where it should be,
    and print the result in the console. Does not move the robot."""
    x, y = robot.location[0], robot.location[1]
    heading = robot.heading() % 360             # what the gyro says
    dx = x - expected[0]
    dy = y - expected[1]
    print("---", label, "check ---")
    print("  expected:", expected)
    print("  robot   : ({:.1f}, {:.1f}, {:.1f})".format(x, y, heading))
    problems = []
    if abs(dx) > XY_TOLERANCE:
        problems.append("x off by {:+.1f} cm".format(dx))
    if abs(dy) > XY_TOLERANCE:
        problems.append("y off by {:+.1f} cm".format(dy))
    if len(expected) == 3:
        dh = (heading - expected[2] + 180) % 360 - 180
        if abs(dh) > HEADING_TOLERANCE:
            problems.append("heading off by {:+.1f} degrees".format(dh))
    if problems:
        print("  PROBLEM:", ", ".join(problems))
    else:
        print("  OK")
print("**navigation functions have been imported**")