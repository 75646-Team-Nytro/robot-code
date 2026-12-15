# mission_06.py  -- Leafcutter Frenzy
# Attachment: on the REAR of the robot.

from pybricks.tools import run_task

START = (85, 62, 227)    # x, y (cm), facing southwest (225)
END = (92, 65.8, 235)    # back where we started


async def mission():
    # Go around the seeds of renewal
    drive_base.move_by(dx=120, dy=-130)
    drive_base.turn(155, absolute=True)
    drive_base.move_by(dx=-330, dy=-135)
    drive_base.turn(90, absolute=True)
    drive_base.move_by(dx=-35, dy=-340)
    drive_base.turn(180, absolute=True)
    drive_base.settings(straight_speed=120)
    # Drive a backward curve to complete Frenzy Leaves
    drive_base.arc(-700, angle=-48)
    # Move forward to clear the mission

# Test this mission alone: put the robot on START by hand, run this file.
if __name__ == "__main__":
    from nytro_robot import Robot
    from navigation import check_location
    robot = Robot()
    robot.start_at(START)
    run_task(mission(robot))
    check_location(robot, END, "Mission 6 END")   # did we end where END says?
