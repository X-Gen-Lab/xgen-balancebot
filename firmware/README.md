# Firmware

This directory holds the Zephyr-oriented BalanceBot-X firmware skeleton.

The first release documents boundaries only. It intentionally avoids half-finished hardware drivers until a board target and bring-up setup exist.

## Layout

```text
app/          balance, shell, and factory-test application entry points
services/     robot capability services
drivers/      device-specific adapters
middleware/   control and robot-domain logic
```

## Boundary

Reusable Zephyr board support and generic platform utilities belong in `xgen-zephyr-platform`. This directory keeps BalanceBot-X application integration.

