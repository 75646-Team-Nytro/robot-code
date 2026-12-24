from pybricks.hubs import PrimeHub
from pybricks.parameters import Color

# ---------------- battery (millivolts) ----------------
BATTERY_FULL = 7000
BATTERY_NOMINAL = 6800
BATTERY_LOW = 6400
BATTERY_CRITICAL = 6000

hub = PrimeHub()


def check_battery():
    mv = hub.battery.voltage()
    volts = "{:.2f} V".format(mv / 1000)
    print("*************************************")
    print("Robot:", hub.system.name())
    if mv >= BATTERY_FULL:
        print("Battery: ", volts, "- Fully charged")
        battery_color = Color.GREEN
    elif mv >= BATTERY_NOMINAL:
        print("Battery: ", volts, "- Nominal")
        battery_color = Color.GREEN
    elif mv >= BATTERY_LOW:
        print("Battery: ", volts, "- Low")
        battery_color = Color.YELLOW
    elif mv >= BATTERY_CRITICAL:
        print("Battery: ", volts, "!!CRITICAL!! Stop and charge battery")
        battery_color = Color.RED
    else:
        print("Battery: ", volts, "!!WARNING!! !!WARNING!! STOP AND CHARGE BATTERY")
        print("Battery: WARNING - charge NOW, robot may not work right", volts)
        battery_color = Color.RED
        hub.speaker.beep(1000, 500)
    print("*************************************")
    hub.light.on(battery_color)


# Runs only when you press Run on this file, not when a block program imports it
if __name__ == "__main__":
    check_battery()