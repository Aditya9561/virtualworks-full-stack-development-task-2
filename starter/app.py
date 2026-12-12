
"""Profile Card Generator (starter). Complete every TODO, then delete the TODO comments.

Run it:
    Windows:        python -m venv .venv
                    .venv\Scripts\python -m pip install -r requirements.txt
                    .venv\Scripts\python app.py
    macOS / Linux:  python3 -m venv .venv
                    .venv/bin/python -m pip install -r requirements.txt
                    .venv/bin/python app.py
Then open http://127.0.0.1:5000
"""
import os

from flask import Flask, jsonify, request

MAX_NAME = 60
MAX_BIO = 280
MAX_URL = 500

app = Flask(__name__)


@app.get("/")
def home():
    return app.send_static_file("index.html")


def validate(data):
    """Returns (profile, errors). profile has name, bio and image_url; errors maps a field name to a message.
    The server is the real check: the browser can be skipped with curl or a script."""
    if not isinstance(data, dict):
        return None, {"form": "Send the profile as a JSON object."}

    errors = {}
    profile = {}

    # Validate name
    name = data.get("name")

    if not isinstance(name, str) or not name.strip():
        errors["name"] = "Name is required."
    elif len(name.strip()) > MAX_NAME:
        errors["name"] = "Name must be 60 characters or fewer."
    else:
        profile["name"] = name.strip()

    # Validate bio
    bio = data.get("bio")

    if not isinstance(bio, str) or not bio.strip():
        errors["bio"] = "Bio is required."
    elif len(bio.strip()) > MAX_BIO:
        errors["bio"] = "Bio must be 280 characters or fewer."
    else:
        profile["bio"] = bio.strip()

    # Validate image URL
    image_url = data.get("image_url")

    if not isinstance(image_url, str) or not image_url.strip():
        errors["image_url"] = "Image URL is required."
    elif len(image_url.strip()) > MAX_URL:
        errors["image_url"] = "Image URL must be 500 characters or fewer."
    elif not image_url.strip().startswith("https://"):
        errors["image_url"] = "Use an https:// address."
    else:
        profile["image_url"] = image_url.strip()

    return profile, errors


@app.post("/profile")
def create_profile():
    profile, errors = validate(request.get_json(silent=True))

    if errors:
        return jsonify({"errors": errors}), 400

    return jsonify(profile), 200


if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", "5000")))
