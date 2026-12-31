# username-to-email

`update_emails.py` goes through every Jamf Pro inventory user with no email and offers to set it to their username. Enter updates the user, `n` (or any other input) skips them. Usernames that aren't email addresses are printed and skipped.

## Running

    .venv/bin/python update_emails.py

README.md has the commands that create `.venv`.

`.env` is gitignored and holds `JAMFPRO_INSTANCE_FQDN`, `JAMFPRO_CLIENT_ID` and `JAMFPRO_CLIENT_SECRET`. The script reads it and exits, naming what is missing, if any are missing or empty.

## Known facts

- It needs jamfpy 3.0.0 or later, the first release with `classic.users`, and python-dotenv.
- The Classic API updates users with PUT. POST creates a new one.
- Any API error stops the script. Rerunning is safe, because updated users now have an email.
- Format and lint with `uvx ruff format` and `uvx ruff check`.
