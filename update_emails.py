# /// script
# requires-python = ">=3.13"
# dependencies = ["jamfpy"]
#
# [tool.uv.sources]
# jamfpy = { path = "../jamfpy-python-sdk-jamfpro" }
# ///
"""Set the email of Jamf Pro users who have none to their username."""

import os
import re
from xml.sax.saxutils import escape

import jamfpy

EMAIL = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")


def main():
    tenant = jamfpy.Tenant(
        fqdn=os.environ["JAMFPRO_INSTANCE_FQDN"],
        auth_method="oauth2",
        client_id=os.environ["JAMFPRO_CLIENT_ID"],
        client_secret=os.environ["JAMFPRO_CLIENT_SECRET"],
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
