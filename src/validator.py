from datetime import datetime as dt, timedelta


class MeasurementValidator:
    """All measurement validation methods."""

    @staticmethod
    def correct_input(measurement) -> bool:
        return isinstance(measurement, dict)

    @staticmethod
    def all_keys_exist(measurement) -> bool:
        req_items = ["device_id", "temperature", "humidity", "pressure", "timestamp"]
        return all(item in measurement for item in req_items)

    @staticmethod
    def validate_device_id(measurement) -> bool:
        device_id = measurement["device_id"]
        return isinstance(device_id, str) and device_id.strip() != ""

    @staticmethod
    def validate_timestamp(measurement) -> bool:
        timestamp = measurement["timestamp"]

        if not isinstance(timestamp, str):
            return False
        
        try:
            return dt.fromisoformat(timestamp).utcoffset() == timedelta(0)
        except ValueError:
            return False

    @staticmethod
    def validate_measurement_types(measurement) -> bool:
        values = [measurement["temperature"], measurement["humidity"], measurement["pressure"]]
        for value in values:
            if not isinstance(value, float):
                return False
        return True

    @staticmethod
    def validate_measurement_ranges(measurement) -> bool:
        temp = measurement["temperature"]
        hum = measurement["humidity"]
        pressure = measurement["pressure"]

        return (
            -40 <= temp <= 60
            and 0 <= hum <= 100
            and 800 <= pressure <= 1100
        )

    @staticmethod
    def validate_measurement(measurement) -> bool:
        return (
            MeasurementValidator.correct_input(measurement)
            and MeasurementValidator.all_keys_exist(measurement)
            and MeasurementValidator.validate_device_id(measurement)
            and MeasurementValidator.validate_timestamp(measurement)
            and MeasurementValidator.validate_measurement_types(measurement)
            and MeasurementValidator.validate_measurement_ranges(measurement)
        )
