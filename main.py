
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


if __name__ == "__main__":
    main()