# Manual Test Cases

## 1. Sensor Device Connection

### Test Environment

- Operating system: Windows
- Python version: 3.11.3
- Test method: Manual verification
- Test script: main.py
- Execution date: 2026-12-08

### Test Results

MT-001 through MT-008

| Test ID | Requirement ID | Acceptance Criteria ID | Description                                                     | Expected Result                                                                                   | Actual Result                                                                               | Status |
| ------- | -------------- | ---------------------- | --------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- | ------ |
| MT-001  | FR-001         | AC-001                 | Verify assigned device ID                                       | ENV-001 and ENV-002                                                                               | Each sensor returns its assigned device ID: ENV-001 and ENV-002, respectively               | PASS   |
| MT-002  | FR-003         | AC-002                 | Verify default connection state                                 | ENV-001 and ENV-002 are disconnected during initialization                                        | Both sensors return False                                                                   | PASS   |
| MT-003  | FR-002         | AC-003                 | Connect device                                                  | ENV-001 and ENV-002 are connected                                                                 | Both sensors return True                                                                    | PASS   |
| MT-004  | FR-002         | AC-004                 | Disconnect device                                               | ENV-001 and ENV-002 are disconnected                                                              | Both sensors return False                                                                   | PASS   |
| MT-005  | FR-002         | AC-005                 | Reconnecting a connected device                                 | ENV-001 stays connected                                                                           | ENV-001 returns True                                                                        | PASS   |
| MT-006  | FR-002         | AC-006                 | Disconnecting an already disconnected device                    | ENV-001 remains disconnected                                                                      | ENV-001 returns False                                                                       | PASS   |
| MT-007  | FR-002, FR-003 | AC-007                 | Verify independent sensor connection states                     | Connecting or disconnecting one sensor shall not affect the connection state of the other sensor. | Both sensors maintained independent connection states throughout all seven execution steps. | PASS   |
| MT-008  | FR-001         | AC-008                 | Verify device IDs remain unchanged during connection operations | ENV-001 and ENV-002 Maintain device IDs                                                           | Both sensors maintain consistent IDs                                                        | PASS   |

### Regression Test Execution

- Execution date: 2026-12-12
- Test cases: MT-001 through MT-008
- Reason: Verify existing sensor connection functionality after
  implementing environmental measurement generation.
- Result: 8 passed, 0 failed.

## 2. Environmental Measurement Generation

### Test Environment

- Operating system: Windows
- Python version: 3.11.3
- Test method: Manual verification
- Test script: main.py
- Execution date: 2026-12-12

### Test Results

MT-009 through MT-018

| Test ID | Requirement ID                         | Acceptance Criteria ID | Description                                                                | Expected Result                                                                   | Actual Result                                                                                                                        | Status |
| ------- | -------------------------------------- | ---------------------- | -------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ------ |
| MT-009  | FR-004, FR-005, FR-006                 | AC-009                 | Get measurement from a connected device                                    | Connected sensors return environmental measurements.                              | Both connected sensors successfully generated measurements.                                                                          | PASS   |
| MT-010  | FR-007                                 | AC-010                 | Disconnected devices raise RuntimeError when getting measurement           | Disconnected sensors raise RuntimeError when measurement generation is attempted. | Both disconnected sensors raised RuntimeError with the expected device-specific message.                                             | PASS   |
| MT-011  | FR-004                                 | AC-011                 | Temperature is within the accepted range                                   | Temperature is between -40 and 60 °C, inclusive.                                  | All six readings were within range: -34.76 to 54.09 °C.                                                                              | PASS   |
| MT-012  | FR-005                                 | AC-012                 | Humidity is within the accepted range                                      | Humidity is between 0 and 100%, inclusive.                                        | All six readings were within range: 9.75 to 92.22%.                                                                                  | PASS   |
| MT-013  | FR-006                                 | AC-013                 | Pressure is within the accepted range                                      | Pressure is between 800 and 1100 hPa, inclusive.                                  | All six readings were within range: 858.13 to 1017.98 hPa.                                                                           | PASS   |
| MT-014  | FR-014                                 | AC-014                 | Each measurement has a valid timestamp                                     | Each measurement contains a valid UTC ISO 8601 timestamp.                         | All six measurements contained ISO 8601 timestamps with the UTC offset +00:00.                                                       | PASS   |
| MT-015  | FR-001                                 | AC-015                 | Each sensor measurement contains the correct device ID                     | ENV-001 and ENV-002 measurements contains the correct device ID                   | Measurements from both sensors contain the correct device ID                                                                         | PASS   |
| MT-016  | FR-004, FR-005, FR-006                 | AC-016                 | Verify measurement data types and decimal precision                        | Temperature, humidity and pressure are floats rounded to two decimal places.      | Explicit float checks passed for both sensors. All six measurements displayed values consistent with rounding to two decimal places. | PASS   |
| MT-017  | FR-001, FR-004, FR-005, FR-006, FR-014 | AC-017                 | Each sensor measurement returns a dictionary with the five required fields | Each measurement contains all five required dictionary keys.                      | All six measurements contained device_id, timestamp, temperature, humidity and pressure.                                             | PASS   |
| MT-018  | FR-001, FR-003                         | AC-018                 | Measurement generation does not change connection state or device ID       | ENV-001 and ENV-002 Maintain device IDs and connection state after measurements   | Both sensors maintain consistent IDs and connection states                                                                           | PASS   |

## 3. Measurement Validation

### Test Environment

- Operating system: Windows
- Python version: 3.11.3
- Test method: Manual verification
- Test script: main.py
- Execution date: 2026-12-29

### Test Results

MT-019 through MT-055

| Test ID | Requirement ID | Acceptance Criteria ID | Description                                          | Expected Result                                                                                              | Actual Result                                                                                           | Status |
| ------- | -------------- | ---------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------- | ------ |
| MT-019  | FR-008         | AC-020                 | Verify dictionary type input                         | Dictionary input is accepted and True is returned.                                                           | Dictionary input was accepted and True was returned.                                                    | PASS   |
| MT-020  | FR-008         | AC-020                 | Verify list type input                               | List input is rejected and False is returned.                                                                | List input was rejected and False was returned.                                                         | PASS   |
| MT-021  | FR-008         | AC-020                 | Verify string type input                             | String input is rejected and False is returned.                                                              | String input was rejected and False was returned.                                                       | PASS   |
| MT-022  | FR-008         | AC-020                 | Verify integer type input                            | Integer input is rejected and False is returned.                                                             | Integer input was rejected and False was returned.                                                      | PASS   |
| MT-023  | FR-008         | AC-020                 | Verify whitespace-only string input                  | Whitespace-only string input is rejected and False is returned.                                              | Whitespace-only string input was rejected and False was returned.                                       | PASS   |
| MT-024  | FR-008         | AC-020                 | Verify empty string input                            | Empty string input is rejected and False is returned.                                                        | Empty string input was rejected and False was returned.                                                 | PASS   |
| MT-025  | FR-008         | AC-021                 | Verify measurement containing all required keys      | Measurement containing all five required keys is accepted and True is returned.                              | All five required keys were present and True was returned.                                              | PASS   |
| MT-026  | FR-008         | AC-021                 | Verify measurement with missing required keys        | Measurement with missing required keys is rejected and False is returned.                                    | Measurement missing humidity and pressure keys was rejected and False was returned.                     | PASS   |
| MT-027  | FR-008         | AC-022                 | Verify valid device ID                               | Non-empty string device ID is accepted and True is returned.                                                 | Device ID ENV-001 was accepted and True was returned.                                                   | PASS   |
| MT-028  | FR-008         | AC-022                 | Verify integer type device ID                        | Integer device ID is rejected and False is returned.                                                         | Device ID 1234 was rejected and False was returned.                                                     | PASS   |
| MT-029  | FR-008         | AC-022                 | Verify whitespace-only device ID                     | Whitespace-only device ID is rejected and False is returned.                                                 | Whitespace-only device ID was rejected and False was returned.                                          | PASS   |
| MT-030  | FR-008         | AC-022                 | Verify empty device ID                               | Empty device ID is rejected and False is returned.                                                           | Empty device ID was rejected and False was returned.                                                    | PASS   |
| MT-031  | FR-008         | AC-023                 | Verify valid UTC timestamp                           | Valid ISO 8601 timestamp with zero UTC offset is accepted and True is returned.                              | Timestamp 2026-12-29T00:44:06.354452+00:00 was accepted and True was returned.                          | PASS   |
| MT-032  | FR-008         | AC-023                 | Verify integer type timestamp                        | Integer timestamp is rejected and False is returned.                                                         | Timestamp 13101995 was rejected and False was returned.                                                 | PASS   |
| MT-033  | FR-008         | AC-023                 | Verify timestamp without timezone information        | Timestamp without timezone information is rejected and False is returned.                                    | Timestamp 2026-12-15T12:00:00 was rejected and False was returned.                                      | PASS   |
| MT-034  | FR-008         | AC-023                 | Verify timestamp with non-zero UTC offset            | Timestamp with a UTC offset other than +00:00 is rejected and False is returned.                             | Timestamp with UTC offset +02:00 was rejected and False was returned.                                   | PASS   |
| MT-035  | FR-008         | AC-023                 | Verify timestamp with incorrect format               | Timestamp not conforming to the accepted ISO 8601 format is rejected and False is returned.                  | Timestamp formatted as DD/MM/YYYY HH:MM:SS was rejected and False was returned.                         | PASS   |
| MT-036  | FR-008         | AC-023                 | Verify timestamp with invalid calendar date          | Timestamp containing an invalid calendar date is rejected and False is returned.                             | Timestamp 2026-02-30T12:00:00+00:00 was rejected and False was returned.                                | PASS   |
| MT-037  | FR-008         | AC-024                 | Verify string type temperature                       | Measurement containing a string temperature value is rejected and False is returned.                         | String temperature value was rejected and False was returned.                                           | PASS   |
| MT-038  | FR-008         | AC-024                 | Verify integer type humidity                         | Measurement containing an integer humidity value is rejected and False is returned.                          | Integer humidity value 33 was rejected and False was returned.                                          | PASS   |
| MT-039  | FR-008         | AC-024                 | Verify list type pressure                            | Measurement containing a list pressure value is rejected and False is returned.                              | List pressure value was rejected and False was returned.                                                | PASS   |
| MT-040  | FR-008         | AC-024                 | Verify valid measurement data types                  | Measurement containing float values for temperature, humidity and pressure is accepted and True is returned. | All three measurement values were floats and True was returned.                                         | PASS   |
| MT-041  | FR-008         | AC-025, AC-026, AC-027 | Verify measurement values within accepted ranges     | Measurement containing values within all permitted ranges is accepted and True is returned.                  | Temperature 5.41 °C, humidity 27.81% and pressure 952.77 hPa were accepted and True was returned.       | PASS   |
| MT-042  | FR-008         | AC-025                 | Verify temperature above maximum boundary            | Temperature above 60 °C is rejected and False is returned.                                                   | Temperature 60.01 °C was rejected and False was returned.                                               | PASS   |
| MT-043  | FR-008         | AC-025                 | Verify temperature below minimum boundary            | Temperature below -40 °C is rejected and False is returned.                                                  | Temperature -40.01 °C was rejected and False was returned.                                              | PASS   |
| MT-044  | FR-008         | AC-026                 | Verify humidity above maximum boundary               | Humidity above 100% is rejected and False is returned.                                                       | Humidity 100.01% was rejected and False was returned.                                                   | PASS   |
| MT-045  | FR-008         | AC-026                 | Verify humidity below minimum boundary               | Humidity below 0% is rejected and False is returned.                                                         | Humidity -0.01% was rejected and False was returned.                                                    | PASS   |
| MT-046  | FR-008         | AC-027                 | Verify pressure above maximum boundary               | Pressure above 1100 hPa is rejected and False is returned.                                                   | Pressure 1100.01 hPa was rejected and False was returned.                                               | PASS   |
| MT-047  | FR-008         | AC-027                 | Verify pressure below minimum boundary               | Pressure below 800 hPa is rejected and False is returned.                                                    | Pressure 799.99 hPa was rejected and False was returned.                                                | PASS   |
| MT-048  | FR-008         | AC-028                 | Verify minimum measurement boundaries                | Temperature -40 °C, humidity 0% and pressure 800 hPa are accepted and True is returned.                      | All minimum boundary values were accepted and True was returned.                                        | PASS   |
| MT-049  | FR-008         | AC-029                 | Verify maximum measurement boundaries                | Temperature 60 °C, humidity 100% and pressure 1100 hPa are accepted and True is returned.                    | All maximum boundary values were accepted and True was returned.                                        | PASS   |
| MT-050  | FR-008         | AC-030                 | Verify positive infinity measurement value           | Measurement containing positive infinity is rejected and False is returned.                                  | Temperature containing positive infinity was rejected and False was returned.                           | PASS   |
| MT-051  | FR-008         | AC-030                 | Verify negative infinity measurement value           | Measurement containing negative infinity is rejected and False is returned.                                  | Pressure containing negative infinity was rejected and False was returned.                              | PASS   |
| MT-052  | FR-008         | AC-030                 | Verify NaN measurement value                         | Measurement containing NaN is rejected and False is returned.                                                | Humidity containing NaN was rejected and False was returned.                                            | PASS   |
| MT-053  | FR-008         | AC-019                 | Verify complete validation of a valid measurement    | Measurement satisfying all validation conditions is accepted and True is returned.                           | ENV-001 measurement passed all validation conditions and True was returned.                             | PASS   |
| MT-054  | FR-008         | AC-025, AC-027         | Verify complete validation of an invalid measurement | Measurement containing out-of-range values is rejected and False is returned.                                | Measurement containing temperature 65.5 °C and pressure 1300.2 hPa was rejected and False was returned. | PASS   |
| MT-055  | FR-008         | AC-031                 | Verify measurement consistency after validation      | Original measurement dictionary remains unchanged after validation.                                          | Original measurement dictionary matched the copy created before validation.                             | PASS   |

### Test Execution Summary

- Total test cases: 37
- Passed: 37
- Failed: 0
- Pass rate: 100%
- Overall result: PASS

### Regression Testing

- Execution date: 2026-12-29
- Test cases: MT-001 through MT-018
- Total test cases: 18
- Passed: 18
- Failed: 0
- Overall result: PASS

All previously implemented sensor connection and measurement
generation functionalities behaved as expected. No regressions
were observed following the implementation of measurement validation.

## 4. Configurable Thresholds

### Test Environment

- Operating system: Windows
- Python version: 3.11.3
- Test method: Manual verification
- Test script: main.py
- Execution date: 2027-01-01

### Test Results

MT-056 through MT-090

| Test ID | Requirement ID | Acceptance Criteria ID | Description                                          | Expected Result                                                                             | Actual Result                                                                                                                                                  | Status |
| ------- | -------------- | ---------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| MT-056  | FR-012         | AC-032                 | Initialize valid threshold configuration             | Valid JSON configuration loads successfully.                                                | Configuration loaded with temperature 10.0–35.0, humidity 30.0–70.0 and pressure 950.0–1050.0.                                                                 | PASS   |
| MT-057  | FR-012         | AC-033                 | Retrieve temperature thresholds                      | Retrieved minimum and maximum match the JSON file.                                          | Retrieved thresholds matched the JSON file.                                                                                                                    | PASS   |
| MT-058  | FR-012         | AC-033                 | Retrieve humidity thresholds                         | Retrieved minimum and maximum match the JSON file.                                          | Retrieved thresholds matched the JSON file.                                                                                                                    | PASS   |
| MT-059  | FR-012         | AC-033                 | Retrieve pressure thresholds                         | Retrieved minimum and maximum match the JSON file.                                          | Retrieved thresholds matched the JSON file.                                                                                                                    | PASS   |
| MT-060  | FR-012         | AC-034                 | Verify list as configuration root                    | ValueError is raised for a non-dictionary root.                                             | ValueError caught; file not a dictionary.                                                                                                                      | PASS   |
| MT-061  | FR-012         | AC-034                 | Verify non-dictionary parameter section              | ValueError is raised for a non-dictionary section.                                          | ValueError caught; file parameter not a dictionary.                                                                                                            | PASS   |
| MT-062  | FR-012         | AC-035                 | Verify missing temperature section                   | ValueError is raised for the missing parameter.                                             | ValueError caught; temperature key missing.                                                                                                                    | PASS   |
| MT-063  | FR-012         | AC-035                 | Verify missing humidity section                      | ValueError is raised for the missing parameter.                                             | ValueError caught; humidity key missing.                                                                                                                       | PASS   |
| MT-064  | FR-012         | AC-035                 | Verify missing pressure section                      | ValueError is raised for the missing parameter.                                             | ValueError caught; pressure key missing.                                                                                                                       | PASS   |
| MT-065  | FR-012         | AC-036                 | Verify missing temperature min                       | ValueError is raised for a missing threshold key.                                           | ValueError: temperature does not contain min or max.                                                                                                           | PASS   |
| MT-066  | FR-012         | AC-036                 | Verify missing temperature max                       | ValueError is raised for a missing threshold key.                                           | ValueError: temperature does not contain min or max.                                                                                                           | PASS   |
| MT-067  | FR-012         | AC-037                 | Verify string temperature minimum                    | ValueError is raised for an invalid numeric type.                                           | ValueError: temperature's min is not a valid number.                                                                                                           | PASS   |
| MT-068  | FR-012         | AC-037                 | Verify boolean humidity maximum                      | ValueError is raised for an invalid numeric type.                                           | ValueError: humidity's max is not a valid number.                                                                                                              | PASS   |
| MT-069  | FR-012         | AC-037                 | Verify list pressure minimum                         | ValueError is raised for an invalid numeric type.                                           | ValueError: pressure's min is not a valid number.                                                                                                              | PASS   |
| MT-070  | FR-012         | AC-037                 | Verify null temperature maximum                      | ValueError is raised for an invalid numeric type.                                           | ValueError: temperature's max is not a valid number.                                                                                                           | PASS   |
| MT-071  | FR-012         | AC-037                 | Verify valid integer thresholds                      | Configuration containing valid integer thresholds is accepted.                              | Initialization succeeded; valid file accepted.                                                                                                                 | PASS   |
| MT-072  | FR-012         | AC-038                 | Verify NaN humidity minimum                          | ValueError is raised for a non-finite threshold.                                            | ValueError: humidity's min is not a valid number.                                                                                                              | PASS   |
| MT-073  | FR-012         | AC-038                 | Verify Positive infinity temperature maximum         | ValueError is raised for a non-finite threshold.                                            | ValueError: temperature's max is not a valid number.                                                                                                           | PASS   |
| MT-074  | FR-012         | AC-038                 | Verify Negative infinity pressure minimum            | ValueError is raised for a non-finite threshold.                                            | ValueError: pressure's min is not a valid number.                                                                                                              | PASS   |
| MT-075  | FR-012         | AC-039, AC-049         | Verify minimum exceeds maximum during initialization | Temperature minimum 35.0 and maximum 10.0 are rejected automatically during initialization. | ValueError: temperature's min is greater or equal to max.                                                                                                      | PASS   |
| MT-076  | FR-012         | AC-040                 | Verify minimum equals maximum                        | Temperature minimum and maximum of 25.0 are rejected.                                       | ValueError: temperature's min is greater or equal to max.                                                                                                      | PASS   |
| MT-077  | FR-012         | AC-041                 | Verify temperature min outside permitted range       | Threshold -40.01 is rejected with ValueError.                                               | ValueError: temperature's min or max is outside accepted range.                                                                                                | PASS   |
| MT-078  | FR-012         | AC-041                 | Verify temperature max outside permitted range       | Threshold 60.01 is rejected with ValueError.                                                | ValueError: temperature's min or max is outside accepted range.                                                                                                | PASS   |
| MT-079  | FR-012         | AC-041                 | Verify humidity min outside permitted range          | Threshold -0.01 is rejected with ValueError.                                                | ValueError: humidity's min or max is outside accepted range.                                                                                                   | PASS   |
| MT-080  | FR-012         | AC-041                 | Verify humidity max outside permitted range          | Threshold 100.01 is rejected with ValueError.                                               | ValueError: humidity's min or max is outside accepted range.                                                                                                   | PASS   |
| MT-081  | FR-012         | AC-041                 | Verify pressure min outside permitted range          | Threshold 799.99 is rejected with ValueError.                                               | ValueError: pressure's min or max is outside accepted range.                                                                                                   | PASS   |
| MT-082  | FR-012         | AC-041                 | Verify pressure max outside permitted range          | Threshold 1100.01 is rejected with ValueError.                                              | ValueError: pressure's min or max is outside accepted range.                                                                                                   | PASS   |
| MT-083  | FR-012         | AC-042                 | Verify all permitted threshold boundaries            | Temperature -40.0–60.0, humidity 0.0–100.0 and pressure 800.0–1100.0 are accepted.          | Initialization succeeded; all permitted boundary values accepted.                                                                                              | PASS   |
| MT-084  | FR-012         | AC-043                 | Initialize using nonexistent configuration file      | FileNotFoundError is raised.                                                                | FileNotFoundError raised for no_file.json.                                                                                                                     | PASS   |
| MT-085  | FR-012         | AC-044                 | Initialize using malformed JSON file                 | JSONDecodeError is raised.                                                                  | JSONDecodeError caught.                                                                                                                                        | PASS   |
| MT-086  | FR-012         | AC-045                 | Load modified configuration thresholds               | A new configuration object loads the modified JSON file without Python source changes.      | Both configuration comparisons passed. Modified values: temperature 10.0–35.0, humidity 30.0–70.0, pressure 850.0–1050.0; original object retained its values. | PASS   |
| MT-087  | FR-012         | AC-046                 | Retrieve unsupported environmental parameter         | ValueError is raised for wind_speed.                                                        | ValueError: Invalid parameter wind_speed.                                                                                                                      | PASS   |
| MT-088  | FR-012         | AC-047                 | Retrieve thresholds using non-string argument        | ValueError is raised for integer argument 1234.                                             | ValueError: Invalid parameter 1234.                                                                                                                            | PASS   |
| MT-089  | FR-012         | AC-048                 | Modify retrieved minimum threshold                   | Changing retrieved temperature minimum to 5.0 leaves stored minimum unchanged.              | Comparison passed; newly retrieved minimum matched the original and dictionaries differed.                                                                     | PASS   |
| MT-090  | FR-012         | AC-048                 | Modify retrieved maximum threshold                   | Changing retrieved humidity maximum to 85.0 leaves stored maximum unchanged.                | Comparison passed; newly retrieved maximum matched the original and dictionaries differed.                                                                     | PASS   |

### Test Execution Summary

- Total test cases: 35
- Passed: 35
- Failed: 0
- Pass rate: 100%
- Acceptance criteria verified: 18/18 (AC-032 through AC-049)
- Overall result: PASS

AC-049 is covered by MT-075, which verifies automatic validation during initialization without an explicit validation method call.

### Regression Testing

- Execution date: 2027-01-01
- Test cases: MT-001 through MT-055
- Total test cases: 55
- Passed: 55
- Failed: 0
- Overall result: PASS

All previously implemented sensor connection, measurement generation and measurement validation functionalities behaved as expected. No regressions were observed following the implementation of configurable thresholds.

### Full Test Execution Summary

- Test cases: MT-001 through MT-090
- Total test cases: 90
- Passed: 90
- Failed: 0
- Pass rate: 100%
- Overall result: PASS

### Testing Notes

- Results are based on the reported manual execution, including visual inspection where no explicit PASS message is printed.
- MT-060 through MT-064 report predefined exception descriptions; exact exception messages were not independently checked by the script.
- MT-071 is recorded as passed based on the reported integer-threshold test; the output alone does not establish the input types.
- MT-086 compares loaded configuration dictionaries directly rather than retrieving the modified values through get_thresholds().
- Acceptance criteria coverage and test pass rate do not represent source code coverage.
