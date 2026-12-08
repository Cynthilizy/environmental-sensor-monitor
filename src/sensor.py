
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