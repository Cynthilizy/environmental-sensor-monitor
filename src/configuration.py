import json
import math


class ThresholdConfiguration:
    """Methods to initialize, validate, and retrieve configuration values"""
    def __init__(self, file_path: str) -> None:
        """Initialize the configuration using a supplied file path."""
        self.file_path = file_path
        self.loaded_config = self.load_configuration()
        self.validate_configuration()

    def load_configuration(self) -> dict:
        """Read the JSON file and return its contents."""
        with open(self.file_path, "r", encoding="utf-8") as raw_file:
            return json.load(raw_file)

    def validate_configuration(self) -> None:
        """Verify that the configuration meets our specifications."""
        loaded_config = self.loaded_config
        boundary = {
            "temperature": {
                "low": -40.0,
                "high": 60.0
            },
            "humidity": {
                "low": 0.0,
                "high": 100.0
            },
            "pressure": {
                "low": 800.0,
                "high": 1100.0
            }
        }

        if not isinstance(loaded_config, dict):
            raise ValueError("loaded configuration is not a dictionary")

        required_config = ["temperature", "humidity", "pressure"]
        accepted_types = [float, int]
        for item in required_config:
            if item not in loaded_config:
                raise ValueError(f"{item} not found in loaded configurations")
            current_item = loaded_config[item]
            if not isinstance(current_item, dict):
                raise ValueError(f"{item} is not a dictionary")
            if "min" not in current_item or "max" not in current_item:
                raise ValueError(f"{item} does not contain min or max")
            current_min = current_item["min"]
            current_max = current_item["max"]
            if (
                type(current_min) not in accepted_types or
                type(current_min) == float and not math.isfinite(current_min)
            ):
                raise ValueError(f"{item}'s min is not a valid number")
            if (
                type(current_max) not in accepted_types or
                type(current_max) == float and not math.isfinite(current_max)
            ):
                raise ValueError(f"{item}'s max is not a valid number")
            if current_min >= current_max:
                raise ValueError(f"{item}'s min is greater or equal to max")
            if not (boundary[item]["low"] <= current_min <= boundary[item]["high"] and 
                boundary[item]["low"] <= current_max <= boundary[item]["high"]
            ):
                raise ValueError(f"{item}'s min or max is outside accepted range")

    def get_thresholds(self, param: str) -> dict:
        """Retrieve the minimum and maximum thresholds for a requested parameter."""
        accepted_params = ["temperature", "humidity", "pressure"]
        if not isinstance(param, str) or param not in accepted_params:
            raise ValueError(f"Invalid parameter {param}")
        return self.loaded_config[param].copy()