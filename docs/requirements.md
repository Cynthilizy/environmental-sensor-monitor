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
