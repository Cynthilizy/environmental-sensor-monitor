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
