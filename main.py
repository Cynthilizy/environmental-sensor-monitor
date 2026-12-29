from datetime import datetime as dt, timezone as tz, timedelta
from src.validator import MeasurementValidator
from src.sensor import EnvironmentalSensor


def bool_converter(ans: bool, expected: bool) -> str:
    if ans is expected:
        return "PASS"
    return "FAIL"

def main() -> None:
#----------------------------------------------------------------------------------------
# Sensor Device Connection Test
#----------------------------------------------------------------------------------------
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

#----------------------------------------------------------------------------------------
# Environmental Measurement Generation Test
#----------------------------------------------------------------------------------------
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

    print("\nStep 17: -------------Disconnect both devices--------")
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

#----------------------------------------------------------------------------------------
# Measurement Validation Test
#----------------------------------------------------------------------------------------
    measurement_copy = sensor_one_measurement.copy()

    print("\nStep 19: --------Dictionary type input-----------")
    print(f"Input type check: {bool_converter(MeasurementValidator.correct_input(sensor_one_measurement), True)}")

    print("\nStep 20: --------List type input-----------")
    list_input = ["This", "is", "wrong"]
    print(f"Input type check: {bool_converter(MeasurementValidator.correct_input(list_input), False)}")

    print("\nStep 21: --------String type input-----------")
    str_input = "This is wrong"
    print(f"Input type check: {bool_converter(MeasurementValidator.correct_input(str_input), False)}")

    print("\nStep 22: --------Int type input-----------")
    int_input = 234
    print(f"Input type check: {bool_converter(MeasurementValidator.correct_input(int_input), False)}")

    print("\nStep 23: --------Whitespace input-----------")
    whitespace_input = " "
    print(f"Input type check: {bool_converter(MeasurementValidator.correct_input(whitespace_input), False)}")

    print("\nStep 24: --------Empty input-----------")
    empty_input = ""
    print(f"Input type check: {bool_converter(MeasurementValidator.correct_input(empty_input), False)}")

    print("\nStep 25: --------Complete required measurement keys-----------")
    print(f"Input keys check: {bool_converter(MeasurementValidator.all_keys_exist(sensor_one_measurement), True)}")

    print("\nStep 26: --------Incomplete required measurement keys-----------")
    incomplete_measurement ={
        "device_id": 1234,
        "temperature": 26.30,
        "timestamp": 13101995
    }
    print(f"Input keys check: {bool_converter(MeasurementValidator.all_keys_exist(incomplete_measurement), False)}")

    print("\nStep 27: --------Device ID type string-----------")
    print(f"device_id check: {bool_converter(MeasurementValidator.validate_device_id(sensor_one_measurement), True)}")

    print("\nStep 28: --------Device ID type int-----------")
    print(f"device_id check: {bool_converter(MeasurementValidator.validate_device_id(incomplete_measurement), False)}")

    print("\nStep 29: --------Device ID whitespace-----------")
    whitespace_id= {"device_id": " "}
    print(f"device_id check: {bool_converter(MeasurementValidator.validate_device_id(whitespace_id), False)}")

    print("\nStep 30: --------Device ID empty-----------")
    empty_id= {"device_id": ""}
    print(f"device_id check: {bool_converter(MeasurementValidator.validate_device_id(empty_id), False)}")

    print("\nStep 31: --------Valid timestamp----------")
    print(f"timestamp check: {bool_converter(MeasurementValidator.validate_timestamp(sensor_one_measurement), True)}")

    print("\nStep 32: --------Invalid timestamp----------")
    print(f"timestamp check: {bool_converter(MeasurementValidator.validate_timestamp(incomplete_measurement), False)}")

    print("\nStep 33: --------No timezone in timestamp----------")
    no_tz = {"timestamp": "2026-12-15T12:00:00"}
    print(f"timestamp check: {bool_converter(MeasurementValidator.validate_timestamp(no_tz), False)}")

    print("\nStep 34: --------Wrong timezone in timestamp----------")
    t_one = dt.now(tz(timedelta(hours=2))).isoformat()
    wrong_tz = {"timestamp": t_one}
    print(f"timestamp check: {bool_converter(MeasurementValidator.validate_timestamp(wrong_tz), False)}")

    print("\nStep 35: --------Wrong format in timestamp----------")
    t_two = dt.now(tz.utc).strftime("%d/%m/%Y %H:%M:%S")
    wrong_format = {"timestamp": t_two}
    print(f"timestamp check: {bool_converter(MeasurementValidator.validate_timestamp(wrong_format), False)}")

    print("\nStep 36: --------Invalid calendar date in timestamp----------")
    inv_date = {"timestamp": "2026-02-30T12:00:00+00:00"}
    print(f"timestamp check: {bool_converter(MeasurementValidator.validate_timestamp(inv_date), False)}")

    print("\nStep 37: --------Str type temperature----------")
    str_temp ={
        "temperature": "wrong",
        "humidity": 99.99,
        "pressure": 1099.99
    }
    print(f"Measurement type check: {bool_converter(MeasurementValidator.validate_measurement_types(str_temp), False)}")

    print("\nStep 38: --------Int type humidity----------")
    int_hum ={
        "temperature": 59.99,
        "humidity": int('33'),
        "pressure": 1099.99
    }
    print(f"Measurement type check: {bool_converter(MeasurementValidator.validate_measurement_types(int_hum), False)}")

    print("\nStep 39: --------List type pressure----------")
    list_pressure ={
        "temperature": -20.13,
        "humidity": 99.99,
        "pressure": ['this', 'is', 'wrong']
    }
    print(f"Measurement type check: {bool_converter(MeasurementValidator.validate_measurement_types(list_pressure), False)}")

    print("\nStep 40: --------Valid type Measurement----------")
    print(f"Measurement type check: {bool_converter(MeasurementValidator.validate_measurement_types(sensor_one_measurement), True)}")

    print("\nStep 41: --------In-range measurement----------")
    print(f"Measurement value check: {bool_converter(MeasurementValidator.validate_measurement_ranges(sensor_one_measurement), True)}")

    print("\nStep 42: --------Out-of-range temperature high----------")
    high_temp ={
        "temperature": 60.01,
        "humidity": 99.99,
        "pressure": 1099.99
    }
    print(f"Measurement value check: {bool_converter(MeasurementValidator.validate_measurement_ranges(high_temp), False)}")

    print("\nStep 43: --------Out-of-range temperature low----------")
    low_temp ={
        "temperature": -40.01,
        "humidity": 0.01,
        "pressure": 800.01
    }
    print(f"Measurement value check: {bool_converter(MeasurementValidator.validate_measurement_ranges(low_temp), False)}")

    print("\nStep 44: --------Out-of-range humidity high----------")
    high_hum ={
        "temperature": 59.99,
        "humidity": 100.01,
        "pressure": 1099.99
    }
    print(f"Measurement value check: {bool_converter(MeasurementValidator.validate_measurement_ranges(high_hum), False)}")

    print("\nStep 45: --------Out-of-range humidity low----------")
    low_hum ={
        "temperature": -39.99,
        "humidity": -0.01,
        "pressure": 800.01
    }
    print(f"Measurement value check: {bool_converter(MeasurementValidator.validate_measurement_ranges(low_hum), False)}")

    print("\nStep 46: --------Out-of-range pressure high----------")
    high_pressure ={
        "temperature": 59.99,
        "humidity": 99.99,
        "pressure": 1100.01
    }
    print(f"Measurement value check: {bool_converter(MeasurementValidator.validate_measurement_ranges(high_pressure), False)}")

    print("\nStep 47: --------Out-of-range pressure low----------")
    low_pressure ={
        "temperature": -39.99,
        "humidity": 0.01,
        "pressure": 799.99
    }
    print(f"Measurement value check: {bool_converter(MeasurementValidator.validate_measurement_ranges(low_pressure), False)}")

    print("\nStep 48: --------Minimum boundary measurement----------")
    min_range ={
        "temperature": -40.00,
        "humidity": 0.00,
        "pressure": 800.00
    }
    print(f"Measurement value check: {bool_converter(MeasurementValidator.validate_measurement_ranges(min_range), True)}")

    print("\nStep 49: --------Maximum boundary measurement----------")
    max_range ={
        "temperature": 60.00,
        "humidity": 100.00,
        "pressure": 1100.00
    }
    print(f"Measurement value check: {bool_converter(MeasurementValidator.validate_measurement_ranges(max_range), True)}")

    print("\nStep 50: --------Positive infinity measurement----------")
    p_inf_range ={
        "temperature": float('inf'),
        "humidity": 100.00,
        "pressure": 1100.00
    }
    print(f"Measurement value check: {bool_converter(MeasurementValidator.validate_measurement_ranges(p_inf_range), False)}")

    print("\nStep 51: --------Negative infinity measurement----------")
    n_inf_range ={
        "temperature": 30.00,
        "humidity": 100.00,
        "pressure": float('-inf')
    }
    print(f"Measurement value check: {bool_converter(MeasurementValidator.validate_measurement_ranges(n_inf_range), False)}")

    print("\nStep 52: --------NaN measurement----------")
    nan_range ={
        "temperature": 60.00,
        "humidity": float('NaN'),
        "pressure": 1100.00
    }
    print(f"Measurement value check: {bool_converter(MeasurementValidator.validate_measurement_ranges(nan_range), False)}")

    print("\nStep 53: --------Input validation valid measurement----------")
    print(f"Input data check: {bool_converter(MeasurementValidator.validate_measurement(sensor_one_measurement), True)}")

    print("\nStep 54: --------Input validation invalid measurement----------")
    wrong_input ={
        "device_id": "ENV-003",
        "temperature": 55.5,
        "humidity": 45.2,
        "pressure": 1300.2,
        "timestamp": "2026-12-14T12:00:00+00:00"
    }
    print(f"Input data check: {bool_converter(MeasurementValidator.validate_measurement(wrong_input), False)}")

    print("\nStep 55: --------Check input consistency after validation steps----------")
    print(bool_converter(sensor_one_measurement == measurement_copy, True))
    

if __name__ == "__main__":
    main()