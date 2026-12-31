# username-to-email

Sets the email of Jamf Pro users who have none to their username, asking about each one.

Install [uv](https://docs.astral.sh/uv/) and create a virtual environment in this folder:

    brew install uv
    uv venv --python 3.13

Install jamfpy and python-dotenv into it. `uv pip` finds `.venv` by itself, so there is no need to activate it:

    uv pip install "jamfpy>=3.0.0" python-dotenv

Check that jamfpy is there. This should show 3.0.0 or later:

    uv pip show jamfpy

Create a `.env` here:

    JAMFPRO_INSTANCE_FQDN=
    JAMFPRO_CLIENT_ID=
    JAMFPRO_CLIENT_SECRET=

Then run:

    .venv/bin/python update_emails.py

Press enter to update a user, or `n` to skip them.
