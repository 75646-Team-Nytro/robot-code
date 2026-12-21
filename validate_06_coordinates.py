# File Name: validation_coordinate_movement.py
# Tests COORDINATE moves -- what go_to() and drive_to() use:
#   1. drive straight FIRST_LEG cm north
#   2. drive_to() a map point diagonally (Pybricks move_by): the robot
#      turns toward the point, then drives straight to it
#   3. turn to face west (an absolute heading)
#   4. after a second button press: go_to() the center of the mat,
#      ending facing north
# It also checks that Pybricks' map matches ours: x = north, y = west.
# Run AFTER the gyro, wheel diameter, wheel track and standard movement
# validations.
#
# STARTING LOCATION -- no jig. Robot in the blue corner, facing NORTH:
#   back of the robot touching the SOUTH wall,
#   right side of the robot touching the EAST wall.
# START = (9, 9.4, 0) is the drive-axle midpoint in that spot:
#   x = 9   cm  = distance from the back of the robot to the drive axle
#   y = 9.4 cm  = distance from the robot's right side to the axle midpoint
# IF THE ROBOT BUILD CHANGES, measure those two distances again and
# update START below.

from pybricks.tools import run_task, wait
from umath import atan2, degrees
from nytro_robot import Robot
from navigation import check_location, go_to
from field import WEST

FIRST_LEG = 5                       # cm straight north first
MOVE_NORTH = (510 + 7 - 24 - 50) / 10   # 44.3 cm north  (old dx)
MOVE_WEST = (235 + 30 - 15) / 10        # 25.0 cm west   (old dy)

START = (9, 9.4, 0)      # no jig: see STARTING LOCATION above
CENTER = (52.2, 100, 0)  # step 4 waypoint: x, y (cm), heading. Change if needed.
AFTER_LEG = (START[0] + FIRST_LEG, START[1])
TARGET = (AFTER_LEG[0] + MOVE_NORTH, AFTER_LEG[1] + MOVE_WEST)
EXPECTED = (TARGET[0], TARGET[1], WEST)
DIAGONAL = degrees(atan2(-MOVE_WEST, MOVE_NORTH)) % 360   # heading on the diagonal

robot = Robot()


def wait_for_any_button():
    """Wait until a button is pressed and let go.
    The CENTER button stops the program in Pybricks, so use LEFT or RIGHT."""
    while not robot.hub.buttons.pressed():
        wait(10)
    while robot.hub.buttons.pressed():
        wait(10)


async def wait_for_any_button_async():
    """Same as wait_for_any_button, for use inside an async function."""
    while not robot.hub.buttons.pressed():
        await wait(10)
    while robot.hub.buttons.pressed():
        await wait(10)


print("HOW TO START THIS TEST (no jig):")
print("  1. Put the robot in the BLUE corner, facing NORTH:")
print("       back of the robot touching the SOUTH wall,")
print("       right side of the robot touching the EAST wall.")
print("     Starting location (drive-axle midpoint):", START)
print("     If the robot build changes, re-measure and update START in this file.")
print("  2. Make sure there is clear mat about", round(FIRST_LEG + MOVE_NORTH), "cm ahead")
print("     and", round(MOVE_WEST), "cm to the left.")
print("  3. Press the LEFT or RIGHT button on the hub, then take your hands off.")
print("     (The CENTER button stops the program.)")
wait_for_any_button()

robot.start_at(START)             # waits until the robot is still
print(" ")
print("Test running. Uses the robot's NORMAL speed and turn settings.")
print("Diagonal heading should be about", round(DIAGONAL, 1), "(north-northwest)")
print("Expected end:", EXPECTED)


async def coordinate_test():
    await robot.straight(FIRST_LEG * 10)          # cm -> mm
    await robot.drive_to(TARGET[0], TARGET[1])    # move_by: turn, then drive
    diagonal_seen = robot.heading() % 360
    await robot.turn_to(WEST)
    await wait(500)

    print(" ")
    print("Diagonal heading: expected", round(DIAGONAL, 1), "  gyro saw", round(diagonal_seen, 1))
    print("WHAT THE ROBOT THINKS (wheels + gyro):")
    check_location(robot, EXPECTED, "Coordinate END")

    print(" ")
    print("NOW MEASURE (drive-axle midpoint, from the blue corner):")
    print("  Expected x (north):", round(EXPECTED[0], 1), "cm   Expected y (west):",
          round(EXPECTED[1], 1), "cm")
    print("  Heading should be 270 (west).  Gyro says:", round(robot.heading() % 360, 1))
    print(" ")
    print("WHAT TO DO WITH THE RESULT:")
    print("  Robot went the wrong way on the diagonal (e.g. EAST instead of west)")
    print("    -> Pybricks' map doesn't match ours: tell the coach, don't use go_to yet")
    print("  Right direction, wrong distance  -> recheck WHEEL_DIAMETER")
    print("  Diagonal heading off by more than 2 degrees -> recheck gyro calibration")
    print("  Robot thinks OK but tape is off  -> wheels slipped: lower speed or acceleration")
    print("  Within 1 cm and 2 degrees is good.")

    # ---------------- step 4: the center of the mat ----------------
    print(" ")
    print("STEP 4: drive to the center of the mat", CENTER)
    print("  Measure the result above first, then leave the robot where it is.")
    print("  Make sure the path to the center is clear of models.")
    print("  Press the LEFT or RIGHT button to go. (CENTER button stops the program.)")
    await wait_for_any_button_async()
    await wait(500)                               # hands off the robot

    await go_to(robot, [CENTER])                  # turn, drive, then face north
    await wait(500)

    print(" ")
    print("WHAT THE ROBOT THINKS (wheels + gyro):")
    check_location(robot, CENTER, "Center of mat")
    print(" ")
    print("NOW MEASURE (drive-axle midpoint, from the blue corner):")
    print("  Expected x (north):", CENTER[0], "cm   Expected y (west):", CENTER[1], "cm")
    print("  Heading should be 0 (north).  Gyro says:", round(robot.heading() % 360, 1))
    print("  Within 1 cm and 2 degrees is good. A longer trip adds up small errors,")
    print("  so 1 to 2 cm off here is still OK.")


run_task(coordinate_test())