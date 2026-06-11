# Firmware Build Plan

The V0 firmware directory already defines three Zephyr application boundaries:

- `app/balance_app`
- `app/shell_app`
- `app/factory_test_app`

Until the V1 board target is created in `xgen-zephyr-platform`, CI validates the application skeletons instead of pretending that a final board build exists.

## Local Skeleton Check

```powershell
python ..\tools\firmware\validate_zephyr_apps.py app
```

Run this command from the `firmware/` directory.

## Future Zephyr Build

After the canonical board target exists, the expected build shape is:

```powershell
west init -l firmware
west update
west build -b balancebot_x_v1 firmware/app/balance_app
west build -b balancebot_x_v1 firmware/app/shell_app
west build -b balancebot_x_v1 firmware/app/factory_test_app
```

The board target should live in the reusable platform layer when it becomes generic enough for `xgen-zephyr-platform`; BalanceBot-X keeps the application integration and robot-specific configuration.
