# Host Bridge

The BalanceBot-X host bridge will reuse `xgen-link` for the device link.

Initial bridge responsibilities:

- Connect to the MCU over USB, CAN, UART, or RS485.
- Forward commands to the MCU.
- Publish telemetry to tools or ROS2.
- Export diagnostics and fault logs.

