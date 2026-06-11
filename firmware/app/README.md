# Firmware Apps

Each directory here is an independent Zephyr application.

## Conventions

- `CMakeLists.txt` defines the Zephyr app entry.
- `prj.conf` holds the app-specific configuration.
- `src/main.c` contains the app entry point.
- `README.md` explains the app's role and current status.

## App Boundaries

- `balance_app`: first V0 control path.
- `shell_app`: debug and parameter shell.
- `factory_test_app`: calibration and manufacturing test entry.

## Role Model

See [the Zephyr app model](../../docs/zh-CN/firmware/app-model.md) for the app-level contract, startup rules, and non-goals.

Each app should stay small and explicit:

- `balance_app` owns the control loop boundary.
- `shell_app` owns diagnostic entry and parameter inspection.
- `factory_test_app` owns bring-up and production validation.
