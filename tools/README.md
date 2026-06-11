# Tools

Project tooling will live here.

Initial focus:

- Documentation build helpers.
- Validation check scripts.
- Bring-up data capture helpers.

## Current Checks

```powershell
python tools\protocol\validate_protocol.py protocol\balancebot_messages.json
python tools\firmware\validate_zephyr_apps.py firmware\app
mkdocs build --strict
```
