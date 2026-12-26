# field.py  (owned by the Mission Strategist)
# Named spots on the mat. x = cm NORTH, y = cm WEST from the blue corner.
# Waypoints are (x, y). Places the robot starts or must face are (x, y, heading).

# Headings
NORTH = 0
EAST = 90
SOUTH = 180
WEST = 270
SOUTHWEST = 225

# ---------------- Launch areas ----------------
# A HOME is where the jig puts the robot: the DRIVE-AXLE MIDPOINT and the
# way the robot faces. Every run starts with robot.start_at(<a HOME>).
# The robot then drives EXACTLY 20 cm straight ahead to its LEAVE spot
# before any turn, to clear the jig and the wall.
#
# Robot: 18.6 cm wide, 20.6 cm long, axle 9 cm from the back,
# centered side to side (9.3 cm). The jig adds room for the attachment
# that hangs over the side, which is why BLUE_HOME_NORTH has y = 13.

# Blue launch (blue corner = 0, 0)
BLUE_HOME_NORTH = (9, 13, NORTH)       # measured with the jig
BLUE_HOME_WEST = (9.3, 9, WEST)        # MEASURE with the jig
LEAVE_BLUE_NORTH = (BLUE_HOME_NORTH[0] + 20, BLUE_HOME_NORTH[1])   # 20 cm north
LEAVE_BLUE_WEST = (BLUE_HOME_WEST[0], BLUE_HOME_WEST[1] + 20)      # 20 cm west

# Red launch (red corner = 0, 200)
RED_HOME_NORTH = (9, 191.5, NORTH)       # MEASURE with the jig
RED_HOME_EAST = (9, 191.5, EAST)        # MEASURE with the jig
LEAVE_RED_NORTH = (RED_HOME_NORTH[0] + 10, RED_HOME_NORTH[1])      # 20 cm north
LEAVE_RED_EAST = (RED_HOME_EAST[0], RED_HOME_EAST[1] - 20)         # 20 cm east

# Where a run ends (drive in and stop; no heading needed)
BLUE_END = (BLUE_HOME_NORTH[0], BLUE_HOME_NORTH[1])
RED_END = (RED_HOME_NORTH[0], RED_HOME_NORTH[1])

# The black line between Mission 6 and Mission 9
LINE_GOAL = (80, 130)         # head this way to find the line
LINE_TURN = (82, 118)         # MEASURE: where the line bends southwest
print("**field constants have been imported**")