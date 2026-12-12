# Profile Card Generator

Profile Card Generator is a web application that allows users to create a profile card by entering their name, bio and profile image URL. It uses Flask for server-side validation and JavaScript to display the generated profile card.

## Screenshots

### Valid Profile Card

![Valid profile card](screenshots/valid-profile.png)

### Invalid Input and Error Message

![Invalid input and error message](screenshots/invalid-profile.png)

## Built with

- Python
- Flask
- HTML
- CSS
- JavaScript (Fetch API)

## Run it on your computer

Requirements: Python 3.10 or newer.

### Windows (PowerShell)

```powershell
cd starter
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python app.py
```

### macOS / Linux

```bash
cd starter
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```

Open http://127.0.0.1:5000 in your browser.

## API

| Method | Path | What it does |
|---|---|---|
| POST | `/profile` | Validates profile details and returns the cleaned profile as JSON. |

### Validation rules

- Name is required and limited to 60 characters.
- Bio is required and limited to 280 characters.
- Image URL is required, limited to 500 characters and must start with `https://`.
- Invalid data returns HTTP 400 with error messages.
- Valid data returns HTTP 200 with profile details.

## How I tested it

Started the Flask server and ran the official checker using:

```bash
python check_profile.py
```

**Test result: 23 passed, 0 failed.**

Also tested HTML input (`<b>hi</b>`) to confirm that user-entered text is displayed safely as plain text.

## Project structure

```text
virtualworks-full-stack-development-task-2/
├── starter/
│   ├── app.py
│   ├── requirements.txt
│   └── static/
│       ├── index.html
│       ├── app.js
│       └── style.css
├── check_profile.py
└── screenshots/
    ├── valid-profile.png
    └── invalid-profile.png
```

## What I learned

- Creating Flask routes and handling POST requests.
- Sending JSON data using JavaScript Fetch API.
- Validating user input on the server.
- Creating dynamic profile cards using JavaScript.
- Displaying user input safely using `textContent`.
- Testing API responses using an automated checker.

## Credits

- VirtualWorks Full Stack Development Internship Task 2 starter files and guidelines.
- Avatar image URLs supplied in `avatar_urls.txt`.