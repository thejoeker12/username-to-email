# username-to-email

Sets the email of Jamf Pro users who have none to their username, asking about each one.

You need [uv](https://docs.astral.sh/uv/), jamfpy checked out on `feat/classic-users` at `../jamfpy-python-sdk-jamfpro`, and a `.env` here:

    JAMFPRO_INSTANCE_FQDN=
    JAMFPRO_CLIENT_ID=
    JAMFPRO_CLIENT_SECRET=

Then run:

    uv run --env-file .env update_emails.py

Press enter to update a user, or `n` to skip them.
