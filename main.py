
from src.sensor import EnvironmentalSensor


def main() -> None:
    """Main function to demonstrate the EnvironmentalSensor class."""
    sensor_one = EnvironmentalSensor("ENV-001")
    sensor_two = EnvironmentalSensor("ENV-002")

    print("\nStep 1: --------Initializing Sensors--------")
    print(f"Sensor {sensor_one.get_device_id()}, connected: {sensor_one.is_connected()}")
    print(f"Sensor {sensor_two.get_device_id()}, connected: {sensor_two.is_connected()}")

    print("\nStep 2: --------Connecting one device-------------------")
    sensor_one.connect()
    print(f"Sensor {sensor_one.get_device_id()}, connected: {sensor_one.is_connected()}")
    print(f"Sensor {sensor_two.get_device_id()}, connected: {sensor_two.is_connected()}")

    print("\nStep 3: --------Reconnecting a connected device-----------------")
    sensor_one.connect()
    print(f"Sensor {sensor_one.get_device_id()}, connected: {sensor_one.is_connected()}")
    print(f"Sensor {sensor_two.get_device_id()}, connected: {sensor_two.is_connected()}")

    print("\nStep 4: --------Connecting the second device-----------------")
    sensor_two.connect()
    print(f"Sensor {sensor_one.get_device_id()}, connected: {sensor_one.is_connected()}")
    print(f"Sensor {sensor_two.get_device_id()}, connected: {sensor_two.is_connected()}")

    print("\nStep 5: ---------Disconnecting one device--------------------")
    sensor_one.disconnect()
    print(f"Sensor {sensor_one.get_device_id()}, connected: {sensor_one.is_connected()}")
    print(f"Sensor {sensor_two.get_device_id()}, connected: {sensor_two.is_connected()}")

    print("\nStep 6: -------------Disconnecting an already disconnected device--------------------")
    sensor_one.disconnect()
    print(f"Sensor {sensor_one.get_device_id()}, connected: {sensor_one.is_connected()}")
    print(f"Sensor {sensor_two.get_device_id()}, connected: {sensor_two.is_connected()}")

    print("\nStep 7: -------------Disconnecting the second device--------------------")
    sensor_two.disconnect()
    print(f"Sensor {sensor_one.get_device_id()}, connected: {sensor_one.is_connected()}")
    print(f"Sensor {sensor_two.get_device_id()}, connected: {sensor_two.is_connected()}")
#-------------------------------------------------------------------------------------------

    print("\nStep 8: -------------Connecting the first device--------------------")
    sensor_one.connect()
    print(f"Sensor {sensor_one.get_device_id()}, connected: {sensor_one.is_connected()}")
    print(f"Sensor {sensor_two.get_device_id()}, connected: {sensor_two.is_connected()}")

    print("\nStep 9: Get measurement from a disconnected device")
    try:
        print(sensor_two.generate_measurement())
    except RuntimeError as ex:
        print(f"PASS - Expected RuntimeError: {ex}")
    except Exception as ex:
        print(f"FAIL - Unexpected exception: {ex}")
    else:
        print("FAIL - Measurement allowed while disconnected")

    print("\nStep 10: -------------Get Measurement from a connected device--------")
    print(f"{sensor_one.generate_measurement()}")

    print("\nStep 11: -------------Get 3 Measurements from same device--------")
    i = 0
    while i < 3:
        print(f"{sensor_one.generate_measurement()}")
        i += 1

    print("\nStep 12: -------------Connect second device--------")
    sensor_two.connect()
    print(f"Sensor {sensor_one.get_device_id()}, connected: {sensor_one.is_connected()}")
    print(f"Sensor {sensor_two.get_device_id()}, connected: {sensor_two.is_connected()}")

    print("\nStep 13: -------------Get Measurement from both devices-------")
    sensor_one_measurement = sensor_one.generate_measurement()
    sensor_two_measurement = sensor_two.generate_measurement()
    print(f"Sensor {sensor_one_measurement['device_id']} measurement: {sensor_one_measurement}")
    print(f"Sensor {sensor_two_measurement['device_id']} measurement: {sensor_two_measurement}")

    print("\nStep 14: -------- confirm all type match in device one dict")
    if (type(sensor_one_measurement["temperature"]) == float
        and type(sensor_one_measurement["humidity"]) == float
        and type(sensor_one_measurement["pressure"]) == float
    ):
        print("PASS: Temp, Hum, Pressure are all float")
    else:
        print(f"FAIL: one or more type error. Temp: {type(sensor_one_measurement['temperature'])},"
            f"Hum: {type(sensor_one_measurement['humidity'])},"
            f"Pressure: {type(sensor_one_measurement['pressure'])}"
        )

    print("\nStep 15: -------- confirm all type match in device two dict")
    if (type(sensor_two_measurement["temperature"]) == float
        and type(sensor_two_measurement["humidity"]) == float
        and type(sensor_two_measurement["pressure"]) == float
    ):
        print("PASS: Temp, Hum, Pressure are all float")
    else:
        print(f"FAIL: one or more type error. Temp: {type(sensor_two_measurement['temperature'])},"
            f"Hum: {type(sensor_two_measurement['humidity'])},"
            f"Pressure: {type(sensor_two_measurement['pressure'])}"
        )

    print("\nStep 16: -------- Verify devices are still connected--------")
    print(f"Sensor {sensor_one.get_device_id()}, connected: {sensor_one.is_connected()}")
    print(f"Sensor {sensor_two.get_device_id()}, connected: {sensor_two.is_connected()}")

    print("\nStep 17: -------------Disconnected both devices--------")
    sensor_one.disconnect()
    sensor_two.disconnect()
    print(f"Sensor {sensor_one.get_device_id()}, connected: {sensor_one.is_connected()}")
    print(f"Sensor {sensor_two.get_device_id()}, connected: {sensor_two.is_connected()}")

    print("\nStep 18: -------------Get Measurement from disconnected devices--------")
    try:
        print(f"Sensor {sensor_one.get_device_id()} measurement: {sensor_one.generate_measurement()}")
    except RuntimeError as ex:
        print(f"PASS, expected exception: {ex}")
    except Exception as ex:
        print(f"FAIL, different exception: {ex}")
    else:
        print("FAIL, no exceptions were thrown")

    try:
        print(f"Sensor {sensor_two.get_device_id()} measurement: {sensor_two.generate_measurement()}")
    except RuntimeError as ex:
        print(f"PASS, expected exception: {ex}")
    except Exception as ex:
        print(f"FAIL, different exception: {ex}")
    else:
        print("FAIL, no exceptions were thrown")

if __name__ == "__main__":
    main()