# username-to-email

Sets the email of Jamf Pro users who have none to their username, asking about each one.

Install [uv](https://docs.astral.sh/uv/), then create a virtual environment with the packages:

    brew install uv
    uv venv --python 3.13
    uv pip install "jamfpy>=3.0.0" python-dotenv

Create a `.env` here:

    JAMFPRO_INSTANCE_FQDN=
    JAMFPRO_CLIENT_ID=
    JAMFPRO_CLIENT_SECRET=

Then run:

    .venv/bin/python update_emails.py

Press enter to update a user, or `n` to skip them.
