# 2026-11-26 
# This library has been depricated and replaced with the Nyro Robot class   #
#############################################################################

"""
move_math.py - the math behind move_to_coordinate, pulled out on its own.

Map coordinates match the BioGlow Cartesian Map PDFs:
  units = centimeters
  +x    = north
  +y    = west
  (Works the same on the Quadrant I page or the Quadrant IV page,
   because only the DIFFERENCE between two points matters.)

drive_base.move_by(dx, dy) needs:
  units = millimeters
  dx    = forward  (the way the robot faced at launch)
  dy    = left     (90 degrees left of the launch direction)
"""

CM_TO_MM = 10


def move_coordinates(origin_x, origin_y, dest_x, dest_y, facing="N"):
    """Return (dx_mm, dy_mm) for drive_base.move_by().

    origin_x, origin_y : where the robot is now (cm, map coordinates)
    dest_x, dest_y     : where the robot should go (cm, map coordinates)
    facing             : which way the robot faced at launch: "N", "E", "S" or "W"
    """
    # Step 1: How far is it on the map?  (destination minus origin)
    delta_x = dest_x - origin_x      # cm toward north
    delta_y = dest_y - origin_y      # cm toward west

    # Step 2: Turn the map distances into the robot's launch directions.
    #         Facing north, the map and the robot line up exactly.
    if facing == "N":                # forward = north, left = west
        forward = delta_x
        left = delta_y
    elif facing == "E":              # forward = east,  left = north
        forward = -delta_y
        left = delta_x
    elif facing == "S":              # forward = south, left = east
        forward = -delta_x
        left = -delta_y
    elif facing == "W":              # forward = west,  left = south
        forward = delta_y
        left = -delta_x
    else:
        raise ValueError("facing must be N, E, S or W")

    # Step 3: Change centimeters into millimeters.
    dx_mm = forward * CM_TO_MM
    dy_mm = left * CM_TO_MM

    return dx_mm, dy_mm


# Try it: from blue launch (9, 9) to the north-west corner (114, 200).
if __name__ == "__main__":
    dx, dy = move_coordinates(9, 9, 114, 200)
    print("move_by(", dx, ",", dy, ")")   # move_by( 1050 , 1910 )
