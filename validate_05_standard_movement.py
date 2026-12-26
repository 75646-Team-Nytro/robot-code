# File Name: validation_standard_movement.py
# Tests the moves every mission uses, together, on an L-shaped path:
#   1. drive straight FIRST_LEG cm north
#   2. turn to face west (an absolute heading, like the runs use)
#   3. drive straight SECOND_LEG cm west
# Run AFTER the gyro, wheel diameter and wheel track validations.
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
from nytro_robot import Robot
from navigation import check_location
from field import WEST

FIRST_LEG = 51      # cm north
SECOND_LEG = 25     # cm west

START = (9, 9.4, 0)      # no jig: see STARTING LOCATION above
CORNER = (START[0] + FIRST_LEG, START[1], WEST)          # where the turn happens
EXPECTED = (CORNER[0], CORNER[1] + SECOND_LEG, WEST)     # where it should stop

robot = Robot()


def wait_for_any_button():
    """Wait until a button is pressed and let go.
    The CENTER button stops the program in Pybricks, so use LEFT or RIGHT."""
    while not robot.hub.buttons.pressed():
        wait(10)
    while robot.hub.buttons.pressed():
        wait(10)


print("HOW TO START THIS TEST (no jig):")
print("  1. Put the robot in the BLUE corner, facing NORTH:")
print("       back of the robot touching the SOUTH wall,")
print("       right side of the robot touching the EAST wall.")
print("     Starting location (drive-axle midpoint):", START)
print("     If the robot build changes, re-measure and update START in this file.")
print("  2. Make sure there is clear mat", FIRST_LEG, "cm ahead and", SECOND_LEG, "cm to the left.")
print("  3. Press the LEFT or RIGHT button on the hub, then take your hands off.")
print("     (The CENTER button stops the program.)")
wait_for_any_button()

robot.start_at(START)             # waits until the robot is still
print(" ")
print("Test running. Uses the robot's NORMAL speed and turn settings.")
print("Expected corner:", CORNER, "  expected end:", EXPECTED)


async def l_path_test():
    await robot.straight(FIRST_LEG * 10)        # cm -> mm
    await robot.turn_to(WEST)
    await robot.straight(SECOND_LEG * 10)
    await wait(500)

    print(" ")
    print("WHAT THE ROBOT THINKS (wheels + gyro):")
    check_location(robot, EXPECTED, "L-path END")

    print(" ")
    print("NOW MEASURE (drive-axle midpoint, from the blue corner):")
    print("  Expected x (north):", EXPECTED[0], "cm   Expected y (west):", EXPECTED[1], "cm")
    print("  Heading should be 270 (west).  Gyro says:", round(robot.heading() % 360, 1))
    print(" ")
    print("WHAT TO DO WITH THE RESULT:")
    print("  x wrong (too far / short north)  -> first straight is off: recheck WHEEL_DIAMETER")
    print("  y wrong (too far / short west)   -> second straight is off: recheck WHEEL_DIAMETER")
    print("  right distance, wrong direction  -> turn is off: recheck gyro calibration")
    print("  robot thinks OK but tape is off  -> wheels slipped: lower the speed or acceleration")
    print("  Within 1 cm and 2 degrees is good.")


run_task(l_path_test())