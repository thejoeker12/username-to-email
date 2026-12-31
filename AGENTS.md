# username-to-email

`update_emails.py` goes through every Jamf Pro inventory user with no email and offers to set it to their username. Enter updates the user, `n` (or any other input) skips them. Usernames that aren't email addresses are printed and skipped.

## Running

    uv run --env-file .env update_emails.py

`.env` is gitignored and holds `JAMFPRO_INSTANCE_FQDN`, `JAMFPRO_CLIENT_ID` and `JAMFPRO_CLIENT_SECRET`.

## Known facts

- It needs `classic.users` from jamfpy, which is not released yet. The script's inline metadata installs jamfpy from `../jamfpy-python-sdk-jamfpro`; remove the `[tool.uv.sources]` block once a release has it.
- The Classic API updates users with PUT. POST creates a new one.
- Any API error stops the script. Rerunning is safe, because updated users now have an email.
- Format and lint with `uvx ruff format` and `uvx ruff check`.
