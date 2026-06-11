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

