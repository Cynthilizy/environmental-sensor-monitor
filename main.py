import os
import json
import tempfile
from datetime import datetime as dt, timezone as tz, timedelta
from src.validator import MeasurementValidator
from src.sensor import EnvironmentalSensor
from src.configuration import ThresholdConfiguration as TC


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

#----------------------------------------------------------------------------------------
# Configuration Validation Test
#----------------------------------------------------------------------------------------

    print("\nStep 56: --------Initialize ThresholdConfiguration----------")
    file_path = "config/thresholds.json"
    threshold_config = TC(file_path)
    print(f"Loaded config: {threshold_config.loaded_config}")

    print("\nStep 57: --------Retrieve temperature threshold----------")
    with open(file_path, "r", encoding="utf-8") as read_file:
        local_file = json.load(read_file)
    loaded_temp = threshold_config.get_thresholds("temperature")
    temp_check = loaded_temp == local_file["temperature"]
    print(f"{bool_converter(temp_check, True)}")

    print("\nStep 58: --------Retrieve humidity threshold----------")
    loaded_hum = threshold_config.get_thresholds("humidity")
    hum_check = loaded_hum == local_file["humidity"]
    print(f"{bool_converter(hum_check, True)}")

    print("\nStep 59: --------Retrieve pressure threshold----------")
    loaded_pressure = threshold_config.get_thresholds("pressure")
    pressure_check = loaded_pressure == local_file["pressure"]
    print(f"{bool_converter(pressure_check, True)}")

    print("\nStep 60: --------Initialize a list file----------")
    list_file = ["temperature", "humidity", "pressure"]
    with tempfile.TemporaryDirectory() as temp_dir:
        list_file_path = os.path.join(temp_dir, "list_file.json")
        with open(list_file_path, "w", encoding="utf-8") as write_list:
            json.dump(list_file, write_list)
        try:
            list_file_init = TC(list_file_path)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError:
            print("PASS: file not a dictionary")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: list file did not throw exception")

    print("\nStep 61: --------Parameter section not a dictionary----------")
    incorrect_dict = {
        "temperature": ["min", "max"],
        "humidity": {
            "min": 30.0,
            "max": 70.0
        },
        "pressure": {
            "min": 950.0,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as temp_d:
        incorrect_dict_param = os.path.join(temp_d, "incorrect_dict_param.json")
        with open(incorrect_dict_param, "w", encoding="utf-8") as incorrect_param:
            json.dump(incorrect_dict, incorrect_param)
        try:
            incorrect_parameter_type = TC(incorrect_dict_param)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError:
            print("PASS: file parameter not a dictionary")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: wrong parameter file did not throw exception")

    print("\nStep 62: --------temperature not found in loaded configurations----------")
    missing_temp = {
        "humidity": {
            "min": 30.0,
            "max": 70.0
        },
        "pressure": {
            "min": 950.0,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as temp_temperature:
        missing_temp_param = os.path.join(temp_temperature, "missing_temp_param.json")
        with open(missing_temp_param, "w", encoding="utf-8") as missing_t:
            json.dump(missing_temp, missing_t)
        try:
            missing_temp_type = TC(missing_temp_param)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError:
            print("PASS: Temperature key missing")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: incomplete file did not throw exception")

    print("\nStep 63: --------humidity not found in loaded configurations----------")
    missing_hum = {
        "temperature": {
            "min": 10.0,
            "max": 35.0
        },
        "pressure": {
            "min": 950.0,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as temp_hum:
        missing_hum_param = os.path.join(temp_hum, "missing_hum_param.json")
        with open(missing_hum_param, "w", encoding="utf-8") as missing_h:
            json.dump(missing_hum, missing_h)
        try:
            missing_hum_type = TC(missing_hum_param)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError:
            print("PASS: Humidity key missing")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: incomplete file did not throw exception")

    print("\nStep 64: --------pressure not found in loaded configurations----------")
    missing_pressure = {
        "temperature": {
            "min": 10.0,
            "max": 35.0
        },
        "humidity": {
            "min": 30.0,
            "max": 70.0
        }
    }
    with tempfile.TemporaryDirectory() as temp_pressure:
        missing_pressure_param = os.path.join(temp_pressure, "missing_pressure_param.json")
        with open(missing_pressure_param, "w", encoding="utf-8") as missing_p:
            json.dump(missing_pressure, missing_p)
        try:
            missing_pressure_type = TC(missing_pressure_param)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError:
            print("PASS: Pressure key missing")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: incomplete file did not throw exception")

    print("\nStep 65: --------temperature does not contain min----------")
    missing_temp_min = {
        "temperature": {
            "max": 35.0
        },
        "humidity": {
            "min": 30.0,
            "max": 70.0
        },
        "pressure": {
            "min": 950.0,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as temp_min:
        missing_temp_min_file = os.path.join(temp_min, "missing_temp_min.json")
        with open(missing_temp_min_file, "w", encoding="utf-8") as missing_t_min:
            json.dump(missing_temp_min, missing_t_min)
        try:
            missing_temp_min_key = TC(missing_temp_min_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: missing min did not throw exception")

    print("\nStep 66: --------temperature does not contain max----------")
    missing_temp_max = {
        "temperature": {
            "min": 10.0
        },
        "humidity": {
            "min": 30.0,
            "max": 70.0
        },
        "pressure": {
            "min": 950.0,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as temp_max:
        missing_temp_max_file = os.path.join(temp_max, "missing_temp_max.json")
        with open(missing_temp_max_file, "w", encoding="utf-8") as missing_t_max:
            json.dump(missing_temp_max, missing_t_max)
        try:
            missing_temp_max_key = TC(missing_temp_max_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: incomplete file did not throw exception")

    print("\nStep 67: --------string threshold----------")
    string_threshold = {
        "temperature": {
            "min": "10.0",
            "max": 35.0
        },
        "humidity": {
            "min": 30.0,
            "max": 70.0
        },
        "pressure": {
            "min": 950.0,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as string_thresh:
        string_threshold_file = os.path.join(string_thresh, "string_threshold.json")
        with open(string_threshold_file, "w", encoding="utf-8") as string_t:
            json.dump(string_threshold, string_t)
        try:
            string_threshold_test = TC(string_threshold_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: wrong param type did not throw exception")
    
    print("\nStep 68: --------boolean threshold----------")
    bool_threshold = {
        "temperature": {
            "min": 10.0,
            "max": 35.0
        },
        "humidity": {
            "min": 30.0,
            "max": False
        },
        "pressure": {
            "min": 950.0,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as bool_thresh:
        bool_threshold_file = os.path.join(bool_thresh, "bool_threshold.json")
        with open(bool_threshold_file, "w", encoding="utf-8") as bool_t:
            json.dump(bool_threshold, bool_t)
        try:
            bool_threshold_test = TC(bool_threshold_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: wrong param type did not throw exception")

    print("\nStep 69: --------list threshold----------")
    list_threshold = {
        "temperature": {
            "min": 10.0,
            "max": 35.0
        },
        "humidity": {
            "min": 30.0,
            "max": 70.0
        },
        "pressure": {
            "min": [950.0, 425.0],
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as list_thresh:
        list_threshold_file = os.path.join(list_thresh, "list_threshold.json")
        with open(list_threshold_file, "w", encoding="utf-8") as list_t:
            json.dump(list_threshold, list_t)
        try:
            list_threshold_test = TC(list_threshold_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: wrong param type did not throw exception")

    print("\nStep 70: --------null threshold----------")
    null_threshold = {
        "temperature": {
            "min": 10.0,
            "max": None
        },
        "humidity": {
            "min": 30.0,
            "max": 70.0
        },
        "pressure": {
            "min": 950.0,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as null_thresh:
        null_threshold_file = os.path.join(null_thresh, "null_threshold.json")
        with open(null_threshold_file, "w", encoding="utf-8") as null_t:
            json.dump(null_threshold, null_t)
        try:
            null_threshold_test = TC(null_threshold_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: wrong param type did not throw exception")

    print("\nStep 71: --------valid integer thresholds----------")
    valid_threshold = {
        "temperature": {
            "min": 10,
            "max": 35
        },
        "humidity": {
            "min": 30,
            "max": 70
        },
        "pressure": {
            "min": 950,
            "max": 1050
        }
    }
    with tempfile.TemporaryDirectory() as valid_thresh:
        valid_threshold_file = os.path.join(valid_thresh, "valid_threshold.json")
        with open(valid_threshold_file, "w", encoding="utf-8") as valid_t:
            json.dump(valid_threshold, valid_t)
        try:
            valid_threshold_test = TC(valid_threshold_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"Fail: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("PASS: valid file accepted")

    print("\nStep 72: --------NaN threshold----------")
    nan_threshold = {
        "temperature": {
            "min": 10.0,
            "max": 35.0
        },
        "humidity": {
            "min": float("NaN"),
            "max": 70.0
        },
        "pressure": {
            "min": 950.0,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as nan_thresh:
        nan_threshold_file = os.path.join(nan_thresh, "nan_threshold.json")
        with open(nan_threshold_file, "w", encoding="utf-8") as nan_t:
            json.dump(nan_threshold, nan_t)
        try:
            nan_threshold_test = TC(nan_threshold_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: wrong param type did not throw exception")

    print("\nStep 73: --------positive infinity----------")
    p_inf_threshold = {
        "temperature": {
            "min": 10.0,
            "max": float("inf")
        },
        "humidity": {
            "min": 30.0,
            "max": 70.0
        },
        "pressure": {
            "min": 950.0,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as p_inf_thresh:
        p_inf_threshold_file = os.path.join(p_inf_thresh, "p_inf_threshold.json")
        with open(p_inf_threshold_file, "w", encoding="utf-8") as p_inf_t:
            json.dump(p_inf_threshold, p_inf_t)
        try:
            p_inf_threshold_test = TC(p_inf_threshold_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: wrong param type did not throw exception")

    print("\nStep 74: --------negative infinity----------")
    n_inf_threshold = {
        "temperature": {
            "min": 10.0,
            "max": 35.0
        },
        "humidity": {
            "min": 30.0,
            "max": 70.0
        },
        "pressure": {
            "min": float("-inf"),
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as n_inf_thresh:
        n_inf_threshold_file = os.path.join(n_inf_thresh, "n_inf_threshold.json")
        with open(n_inf_threshold_file, "w", encoding="utf-8") as n_inf_t:
            json.dump(n_inf_threshold, n_inf_t)
        try:
            n_inf_threshold_test = TC(n_inf_threshold_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: wrong param type did not throw exception")

    print("\nStep 75: --------Minimum exceeds maximum----------")
    min_exceed_max = {
        "temperature": {
            "min": 35.0,
            "max": 10.0
        },
        "humidity": {
            "min": 30.0,
            "max": 70.0
        },
        "pressure": {
            "min": 950.0,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as min_exceed_max_thresh:
        min_exceed_max_threshold_file = os.path.join(min_exceed_max_thresh, "min_exceed_max_threshold.json")
        with open(min_exceed_max_threshold_file, "w", encoding="utf-8") as min_exceed_max_t:
            json.dump(min_exceed_max, min_exceed_max_t)
        try:
            min_exceed_max_threshold_test = TC(min_exceed_max_threshold_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: wrong param did not throw exception")

    print("\nStep 76: --------Minimum equals maximum----------")
    min_equal_max = {
        "temperature": {
            "min": 25.0,
            "max": 25.0
        },
        "humidity": {
            "min": 30.0,
            "max": 70.0
        },
        "pressure": {
            "min": 950.0,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as min_equal_max_thresh:
        min_equal_max_threshold_file = os.path.join(min_equal_max_thresh, "min_equal_max_threshold.json")
        with open(min_equal_max_threshold_file, "w", encoding="utf-8") as min_equal_max_t:
            json.dump(min_equal_max, min_equal_max_t)
        try:
            min_equal_max_threshold_test = TC(min_equal_max_threshold_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: wrong param did not throw exception")

    print("\nStep 77: --------Temperature below range----------")
    temp_below = {
        "temperature": {
            "min": -40.01,
            "max": 35.0
        },
        "humidity": {
            "min": 30.0,
            "max": 70.0
        },
        "pressure": {
            "min": 950.0,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as temp_below_thresh:
        temp_below_threshold_file = os.path.join(temp_below_thresh, "temp_below_threshold.json")
        with open(temp_below_threshold_file, "w", encoding="utf-8") as temp_below_t:
            json.dump(temp_below, temp_below_t)
        try:
            temp_below_threshold_test = TC(temp_below_threshold_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: wrong param did not throw exception")

    print("\nStep 78: --------Temperature above range----------")
    temp_above = {
        "temperature": {
            "min": 10.0,
            "max": 60.01
        },
        "humidity": {
            "min": 30.0,
            "max": 70.0
        },
        "pressure": {
            "min": 950.0,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as temp_above_thresh:
        temp_above_threshold_file = os.path.join(temp_above_thresh, "temp_above_threshold.json")
        with open(temp_above_threshold_file, "w", encoding="utf-8") as temp_above_t:
            json.dump(temp_above, temp_above_t)
        try:
            temp_above_threshold_test = TC(temp_above_threshold_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: wrong param did not throw exception")

    print("\nStep 79: --------Humidity below range----------")
    hum_below = {
        "temperature": {
            "min": 10.0,
            "max": 35.0
        },
        "humidity": {
            "min": -0.01,
            "max": 70.0
        },
        "pressure": {
            "min": 950.0,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as hum_below_thresh:
        hum_below_threshold_file = os.path.join(hum_below_thresh, "hum_below_threshold.json")
        with open(hum_below_threshold_file, "w", encoding="utf-8") as hum_below_t:
            json.dump(hum_below, hum_below_t)
        try:
            hum_below_threshold_test = TC(hum_below_threshold_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: wrong param did not throw exception")

    print("\nStep 80: --------Humidity above range----------")
    hum_above = {
        "temperature": {
            "min": 10.0,
            "max": 35.0
        },
        "humidity": {
            "min": 30.0,
            "max": 100.01
        },
        "pressure": {
            "min": 950.0,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as hum_above_thresh:
        hum_above_threshold_file = os.path.join(hum_above_thresh, "hum_above_threshold.json")
        with open(hum_above_threshold_file, "w", encoding="utf-8") as hum_above_t:
            json.dump(hum_above, hum_above_t)
        try:
            hum_above_threshold_test = TC(hum_above_threshold_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: wrong param did not throw exception")

    print("\nStep 81: --------Pressure below range----------")
    pressure_below = {
        "temperature": {
            "min": 10.0,
            "max": 35.0
        },
        "humidity": {
            "min": 30.0,
            "max": 70.0
        },
        "pressure": {
            "min": 799.99,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as pressure_below_thresh:
        pressure_below_threshold_file = os.path.join(pressure_below_thresh, "pressure_below_threshold.json")
        with open(pressure_below_threshold_file, "w", encoding="utf-8") as pressure_below_t:
            json.dump(pressure_below, pressure_below_t)
        try:
            pressure_below_threshold_test = TC(pressure_below_threshold_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: wrong param did not throw exception")

    print("\nStep 82: --------Pressure above range----------")
    pressure_above = {
        "temperature": {
            "min": 10.0,
            "max": 35.0
        },
        "humidity": {
            "min": 30.0,
            "max": 70.0
        },
        "pressure": {
            "min": 950.0,
            "max": 1100.01
        }
    }
    with tempfile.TemporaryDirectory() as pressure_above_thresh:
        pressure_above_threshold_file = os.path.join(pressure_above_thresh, "pressure_above_threshold.json")
        with open(pressure_above_threshold_file, "w", encoding="utf-8") as pressure_above_t:
            json.dump(pressure_above, pressure_above_t)
        try:
            pressure_above_threshold_test = TC(pressure_above_threshold_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: wrong param did not throw exception")

    print("\nStep 83: --------Valid temperature, humidity, pressure boundaries----------")
    valid_data = {
        "temperature": {
            "min": -40.0,
            "max": 60.0
        },
        "humidity": {
            "min": 0.0,
            "max": 100.0
        },
        "pressure": {
            "min": 800.0,
            "max": 1100.0
        }
    }
    with tempfile.TemporaryDirectory() as valid_data_thresh:
        valid_data_threshold_file = os.path.join(valid_data_thresh, "valid_data_threshold.json")
        with open(valid_data_threshold_file, "w", encoding="utf-8") as valid_data_t:
            json.dump(valid_data, valid_data_t)
        try:
            valid_data_threshold_test = TC(valid_data_threshold_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"FAIL: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("PASS: all permitted boundary values accepted")

    print("\nStep 84: --------Initialize using a nonexistent configuration file----------")
    with tempfile.TemporaryDirectory() as no_data:
        no_file = os.path.join(no_data, "no_file.json")
        try:
            no_file_test = TC(no_file)
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except FileNotFoundError as ex:
            print(f"PASS: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: invalid file passed")

    print("\nStep 85: --------Initialize using a malformed JSON file----------")
    malformed_data = """
        "temperature": {
            "min": -40.0,
            "max": 60.0
        }
        "humidity": {
            "min": 0.0,
            "max": 100.0
        },
        "pressure": {
            "min": 800.0,
            "max": 1100.0
        }
    """
    with tempfile.TemporaryDirectory() as malformed_data_thresh:
        malformed_data_threshold_file = os.path.join(malformed_data_thresh, "malformed_data_threshold.json")
        with open(malformed_data_threshold_file, "w", encoding="utf-8") as malformed_data_t:
            malformed_data_t.write(malformed_data)
        try:
            malformed_data_threshold_test = TC(malformed_data_threshold_file)
        except json.JSONDecodeError:
            print("PASS: Json decode error")
        except ValueError as ex:
            print(f"FAIL: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print("FAIL: malformed data executed")

    print("\nStep 86: --------Load modified configuration thresholds----------")
    unmodified_data = {
        "temperature": {
            "min": -40.0,
            "max": 60.0
        },
        "humidity": {
            "min": 0.0,
            "max": 100.0
        },
        "pressure": {
            "min": 800.0,
            "max": 1100.0
        }
    }
    modified_data = {
        "temperature": {
            "min": 10.0,
            "max": 35.0
        },
        "humidity": {
            "min": 30.0,
            "max": 70.0
        },
        "pressure": {
            "min": 850.0,
            "max": 1050.0
        }
    }
    with tempfile.TemporaryDirectory() as unmodified_data_thresh:
        unmodified_data_threshold_file = os.path.join(unmodified_data_thresh, "unmodified_data_threshold.json")
        with open(unmodified_data_threshold_file, "w", encoding="utf-8") as unmodified_data_t:
            json.dump(unmodified_data, unmodified_data_t)
        try:
            unmodified_data_threshold_test = TC(unmodified_data_threshold_file)
            unmodified_pass = unmodified_data_threshold_test.loaded_config == unmodified_data
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"FAIL: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print(f"{bool_converter(unmodified_pass, True)}")

        with open(unmodified_data_threshold_file, "w", encoding="utf-8") as unmodified_data_t:
            json.dump(modified_data, unmodified_data_t)
        try:
            modified_data_threshold_test = TC(unmodified_data_threshold_file)
            modified_pass = modified_data_threshold_test.loaded_config == modified_data
        except json.JSONDecodeError:
            print("FAIL: Json decode error")
        except ValueError as ex:
            print(f"FAIL: {ex}")
        except Exception as ex:
            print(f"FAIL: different exception caught: {ex}")
        else:
            print(f"{bool_converter(modified_pass, True)}")
            print(f"unmodified data: {unmodified_data_threshold_test.loaded_config}")
            print(f"modified data: {modified_data_threshold_test.loaded_config}")

    print("\nStep 87: --------Retrieve unsupported environmental parameter----------")
    try:
        threshold_config.get_thresholds("wind_speed")
    except ValueError as ex:
        print(f"PASS: {ex}")
    except Exception as ex:
        print(f"FAIL: {ex}")
    else:
        print("FAIL: invalid parameter passed")

    print("\nStep 88: --------Retrieve thresholds using a non-string argument----------")
    try:
        threshold_config.get_thresholds(1234)
    except ValueError as ex:
        print(f"PASS: {ex}")
    except Exception as ex:
        print(f"FAIL: {ex}")
    else:
        print("FAIL: invalid parameter passed")

    print("\nStep 89: --------Modify retrieved minimum threshold----------")
    try:
        fetched_temp = threshold_config.get_thresholds("temperature")
        min_temp = fetched_temp["min"]
        fetched_temp["min"] = 5.0
        fetched_new_temp = threshold_config.get_thresholds("temperature")
        min_pass = min_temp == fetched_new_temp["min"] and fetched_temp != fetched_new_temp
    except Exception as ex:
        print(f"FAIL: {ex}")
    else:
        print(f"{bool_converter(min_pass, True)}")

    print("\nStep 90: --------Modify retrieved maximum threshold----------")
    try:
        fetched_hum = threshold_config.get_thresholds("humidity")
        max_hum = fetched_hum["max"]
        fetched_hum["max"] = 85.0
        fetched_new_hum = threshold_config.get_thresholds("humidity")
        max_pass = max_hum == fetched_new_hum["max"] and fetched_hum != fetched_new_hum
    except Exception as ex:
        print(f"FAIL: {ex}")
    else:
        print(f"{bool_converter(max_pass, True)}")


if __name__ == "__main__":
    main()