# Functional Requirements

| Requirement ID | Description                                                                            |
| -------------- | -------------------------------------------------------------------------------------- |
| FR-001         | The system shall simulate an environmental measurement device with a unique device ID. |
| FR-002         | The system shall allow a device to connect and disconnect.                             |
| FR-003         | The system shall report the current device connection status.                          |
| FR-004         | The system shall generate temperature readings in °C.                                  |
| FR-005         | The system shall generate relative humidity readings in %.                             |
| FR-006         | The system shall generate atmospheric pressure readings in hPa.                        |
| FR-007         | The system shall prevent measurements when the device is disconnected.                 |
| FR-008         | The system shall validate measurement values.                                          |
| FR-009         | The system shall generate alarms when measurements exceed configured thresholds.       |
| FR-010         | The system shall store valid measurements in a CSV file.                               |
| FR-011         | The system shall calculate minimum, maximum and average measurement values.            |
| FR-012         | The system shall support configurable alarm thresholds.                                |
| FR-013         | The system shall support simulated device failures for testing purposes.               |
| FR-014         | The system shall associate each measurement with a timestamp.                          |

## Sensor Device - Acceptance Criteria

| ID     | Expected behaviour                                                   |
| ------ | -------------------------------------------------------------------- |
| AC-001 | A newly created sensor has the supplied device ID.                   |
| AC-002 | A newly created sensor is disconnected by default.                   |
| AC-003 | Connecting a sensor changes its connection state to True.            |
| AC-004 | Disconnecting a sensor changes its connection state to False.        |
| AC-005 | Connecting an already connected sensor leaves it connected.          |
| AC-006 | Disconnecting an already disconnected sensor leaves it disconnected. |
| AC-007 | Multiple sensor objects maintain independent connection states.      |
| AC-008 | Connecting or disconnecting does not change the device ID.           |

## Environmental Measurement Generation — Acceptance Criteria

| ID     | Expected behaviour                                                                 |
| ------ | ---------------------------------------------------------------------------------- |
| AC-009 | A connected sensor can generate a measurement.                                     |
| AC-010 | A disconnected sensor cannot generate a measurement and raises a RuntimeError.     |
| AC-011 | Temperature is generated within -40 to 60 °C.                                      |
| AC-012 | Relative humidity is generated within 0 to 100%.                                   |
| AC-013 | Atmospheric pressure is generated within 800 to 1100 hPa.                          |
| AC-014 | Each measurement contains a valid UTC timestamp in ISO 8601 format.                |
| AC-015 | Each measurement contains the originating sensor's device ID.                      |
| AC-016 | All three measurement values are floats rounded to two decimal places.             |
| AC-017 | Each measurement returns a dictionary containing all five required fields.         |
| AC-018 | Measurement generation does not change the sensor's connection state or device ID. |

## Measurement Validation - Acceptance Criteria

| ID     | Expected behaviour                                                                   |
| ------ | ------------------------------------------------------------------------------------ |
| AC-019 | Accept a valid measurement dictionary.                                               |
| AC-020 | Reject input that is not of dictionary type.                                         |
| AC-021 | Reject measurements with missing required keys.                                      |
| AC-022 | Reject invalid, empty or whitespace-only device IDs.                                 |
| AC-023 | Reject invalid timestamps or timestamps without a zero UTC offset.                   |
| AC-024 | Reject measurement values that are not of type float.                                |
| AC-025 | Reject temperature values outside the range of −40 to 60 °C.                         |
| AC-026 | Reject humidity values outside the range of 0 to 100%.                               |
| AC-027 | Reject pressure values outside the range of 800 to 1100 hPa.                         |
| AC-028 | Accept measurement values at their minimum boundaries.                               |
| AC-029 | Accept measurement values at their maximum boundaries.                               |
| AC-030 | Reject non-finite measurement values (NaN, positive infinity and negative infinity). |
| AC-031 | Ensure validation does not modify the original measurement dictionary.               |

## Configurable Thresholds - Specifications

### Default Alarm Thresholds

| Parameter   | Unit | Valid Measurement Range | Minimum Threshold | Maximum Threshold |
| ----------- | ---- | ----------------------- | ----------------- | ----------------- |
| Temperature | °C   | -40 to 60               | 10.0              | 35.0              |
| Humidity    | %    | 0 to 100                | 30.0              | 70.0              |
| Pressure    | hPa  | 800 to 1100             | 950.0             | 1050.0            |

### Configuration Validation Rules

| ID     | Specification                                                            |
| ------ | ------------------------------------------------------------------------ |
| CS-001 | Configuration shall be loaded from a JSON file.                          |
| CS-002 | Configuration shall contain temperature, humidity and pressure sections. |
| CS-003 | Each parameter shall contain min and max thresholds.                     |
| CS-004 | Threshold values shall be integers or floats, excluding Booleans.        |
| CS-005 | Threshold values shall be finite.                                        |
| CS-006 | Minimum threshold shall be strictly less than maximum threshold.         |
| CS-007 | Thresholds shall remain within the permitted measurement ranges.         |
| CS-008 | Missing configuration files shall raise FileNotFoundError.               |
| CS-009 | Malformed JSON shall raise JSONDecodeError.                              |
| CS-010 | Invalid configuration content shall raise ValueError.                    |
| CS-011 | Thresholds shall be changeable without modifying Python source code.     |

## Configurable Thresholds - Acceptance Criteria

Requirement: FR-012

| ID     | Expected behaviour                                                                            |
| ------ | --------------------------------------------------------------------------------------------- |
| AC-032 | Successfully load a valid JSON configuration file.                                            |
| AC-033 | Retrieve configured minimum and maximum thresholds for each environmental parameter.          |
| AC-034 | Reject configuration with an invalid structure.                                               |
| AC-035 | Reject configuration with missing environmental parameters.                                   |
| AC-036 | Reject configuration with missing minimum or maximum thresholds.                              |
| AC-037 | Reject threshold values that are not valid numeric types.                                     |
| AC-038 | Reject non-finite threshold values.                                                           |
| AC-039 | Reject configurations where minimum threshold exceeds maximum threshold.                      |
| AC-040 | Reject configurations where minimum and maximum thresholds are equal.                         |
| AC-041 | Reject thresholds outside the permitted measurement ranges.                                   |
| AC-042 | Accept thresholds at the permitted measurement boundaries.                                    |
| AC-043 | Raise FileNotFoundError when the configuration file does not exist.                           |
| AC-044 | Raise JSONDecodeError when the configuration file contains malformed JSON.                    |
| AC-045 | Successfully load modified thresholds without changing Python source code.                    |
| AC-046 | Reject unsupported environmental parameter names with ValueError.                             |
| AC-047 | Reject non-string parameter arguments with ValueError.                                        |
| AC-048 | Modifying a retrieved minimum or maximum threshold shall not modify the stored configuration. |
| AC-049 | Automatically validate the loaded configuration during object initialization.                 |
