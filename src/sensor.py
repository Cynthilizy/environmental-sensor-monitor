import random
from datetime import datetime as dt, timezone as tz

class EnvironmentalSensor:
    """A class representing an environmental sensor device."""

    def __init__(self, device_id: str) -> None:
        """Initialize the sensor with a device ID."""
        self.device_id = device_id
        self.connected = False

    def connect(self) -> None:
        """Connect the sensor to the system."""
        self.connected = True

    def disconnect(self) -> None:
        """Disconnect the sensor from the system."""
        self.connected = False

    def is_connected(self) -> bool:
        """Return True if the sensor is connected, False otherwise."""
        return self.connected

    def get_device_id(self) -> str:
        """Return the device ID of the sensor."""
        return self.device_id

    def generate_measurement(self) -> dict:
        """Generate a random environmental measurement."""
        current_device = self.get_device_id()
        if not self.connected:
            raise RuntimeError(f"Device {current_device} is not connected")
        random_temp = round(random.uniform(-40, 60), 2)
        random_hum = round(random.uniform(0, 100), 2)
        random_pressure = round(random.uniform(800, 1100), 2)
        current_time = dt.now(tz.utc).isoformat()

        measurement_dict = {
            "device_id": current_device,
            "timestamp": current_time,
            "temperature": random_temp,
            "humidity": random_hum,
            "pressure": random_pressure
        }

        return measurement_dict