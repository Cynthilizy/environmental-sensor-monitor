# Test Cases

## Sensor Device - Manual Tests

### Test Environment

- Operating system: Windows
- Python version: 3.11.3
- Test method: Manual verification
- Test script: main.py
- Execution date: 2026-12-08

### Test Results

| Test ID | Requirement ID | Acceptance Criteria ID | Description                                                     | Expected Result                                                                                   | Actual Result                                                                               | Status |
| ------- | -------------- | ---------------------- | --------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- | ------ |
| MT-001  | FR-001         | AC-001                 | Verify assigned device ID                                       | ENV-001 and ENV-002                                                                               | Each sensor returns its assigned device ID: ENV-001 and ENV-002, respectively               | PASS   |
| MT-002  | FR-003         | AC-002                 | Verify default connection state                                 | ENV-001 and ENV-002 are disconnected during initialization                                        | Both sensors returns False                                                                  | PASS   |
| MT-003  | FR-002         | AC-003                 | Connect device                                                  | ENV-001 and ENV-002 are connected                                                                 | Both sensors returns True                                                                   | PASS   |
| MT-004  | FR-002         | AC-004                 | Disconnect device                                               | ENV-001 and ENV-002 are disconnected                                                              | Both sensors returns False                                                                  | PASS   |
| MT-005  | FR-002         | AC-005                 | Reconnecting a connected device                                 | ENV-001 stays connected                                                                           | ENV-001 returns True                                                                        | PASS   |
| MT-006  | FR-002         | AC-006                 | Disconnecting an already disconnected device                    | ENV-001 remains disconnected                                                                      | ENV-001 returns False                                                                       | PASS   |
| MT-007  | FR-002, FR-003 | AC-007                 | Verify independent sensor connection states                     | Connecting or disconnecting one sensor shall not affect the connection state of the other sensor. | Both sensors maintained independent connection states throughout all seven execution steps. | PASS   |
| MT-008  | FR-001         | AC-008                 | Verify device IDs remain unchanged during connection operations | ENV-001 and ENV-002 Maintain device IDs                                                           | Both sensors maintain consistent IDs                                                        | PASS   |
