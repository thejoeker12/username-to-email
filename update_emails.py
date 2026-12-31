"""Set the email of Jamf Pro users who have none to their username."""

import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

import jamfpy
from dotenv import dotenv_values

ENV_FILE = Path(__file__).with_name(".env")
ENV_NAMES = ["JAMFPRO_INSTANCE_FQDN", "JAMFPRO_CLIENT_ID", "JAMFPRO_CLIENT_SECRET"]
EMAIL = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")


def main():
    env = dotenv_values(ENV_FILE)
    missing = [name for name in ENV_NAMES if not env.get(name)]
    if missing:
        sys.exit(f"Missing or empty in {ENV_FILE}: {', '.join(missing)}")

    tenant = jamfpy.Tenant(
        fqdn=env["JAMFPRO_INSTANCE_FQDN"],
        auth_method="oauth2",
        client_id=env["JAMFPRO_CLIENT_ID"],
        client_secret=env["JAMFPRO_CLIENT_SECRET"],
    )
    users = tenant.classic.users

    response = users.get_all()
    response.raise_for_status()

    # The list only has ids and names, so each user is fetched to see their email.
    for listed_user in response.json()["users"]:
        user_id = listed_user["id"]
        response = users.get_by_id(user_id)
        response.raise_for_status()
        user = response.json()["user"]
        username = user["name"]

        if user["email"]:
            continue

        if not EMAIL.fullmatch(username):
            print(f"{username}: skipped, username is not an email address")
            continue

        print(f"current username: {username}")
        print("current email:    null")
        answer = input("press enter to set email to username, n to skip: ")
        if answer != "":
            continue

        body = f"<user><email>{escape(username)}</email></user>"
        users.update_by_id(user_id, body).raise_for_status()
        print("  updated")


if __name__ == "__main__":
    main()
