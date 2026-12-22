# mission_15.py  -- Biocentric Architecture
# Closes the sunroof and opens the compost door.
# Attachment: FRONT motor, CUSTOM gear ratio (36/28 * 28/12 = 3.0).
# Robot with this attachment: 38.5 cm long (29 cm in front of the axle).
#
# The RUN FILE gets the arm ready before this mission (see the test below):
#   set the CUSTOM gear ratio, home() the arm, then reset_angle(-25).
# After that, arm angles are measured FROM LEVEL:
#   0 = arm level, 90 = straight up, -25 = back down on its rest.

from pybricks.tools import multitask, run_task

START = (0, 0, 0)     # TODO: x, y (cm), heading -- measure on the mat
END = (0, 0, 0)       # TODO: 5 cm in front of START, same heading
                      # (the robot drives 30 cm in and backs up 25 cm)

ARM_REST = -25        # arm back down on its rest


async def mission(robot):
    arm = robot.front_attachment
    arm.set_ratio(robot.CUSTOM_GEAR_RATIO)
    await arm.home()
    arm.reset_angle(ARM_REST)    # rest is 8° below level + 17° of gear slack
    # Raise the arm to clear the mission and move forward
    robot.settings(straight_speed=250)
    await multitask(
        arm.run_to(9, speed=83),
        robot.straight(400),
    )

    # Slow down for the final approach, until the robot touches the mission
    robot.settings(straight_speed=50)
    await robot.straight(50)

    # Lower the arm, then back up: closes the sunroof and opens the compost door
    await arm.run_to(ARM_REST, speed=100)
    await robot.straight(-70)

    # Raise the arm and back up to clear the mission
    await arm.run_to(8, speed=100)
    await robot.straight(-50)

    # Drop the arm to its rest while backing away
    robot.settings(straight_speed=250)
    await multitask(
        robot.straight(-350),
        arm.run_to(ARM_REST, speed=30),
    )

    robot.set_speed(100)    # put the normal speeds back for the next mission


# Test this mission alone: put the robot on START by hand, run this file.
if __name__ == "__main__":
    from nytro_robot import Robot
    robot = Robot()
    robot.start_at(START)

    async def test():
        # Same arm setup the run file does
        arm = robot.front_attachment
        arm.set_ratio(robot.CUSTOM_GEAR_RATIO)
        await arm.home()
        arm.reset_angle(-25)
        await mission(robot)

    run_task(test())