# Password Generator Website

A beginner-friendly password generator website built with Python, Flask, HTML, CSS and JavaScript.

## Features
- Choose a password length from 4 to 64 characters.
- Include letters, numbers and/or symbols.
- Generate a password using Python's `secrets` module.
- Copy the generated password.
- Responsive layout for desktop and mobile.

## Project structure
```text
password-generator-website/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Run locally
1. Install Python 3.8 or newer.
2. Open a terminal in this project folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the app:
   ```bash
   python app.py
   ```
5. Open http://127.0.0.1:5000 in your browser.

## GitHub
Create a repository named `password-generator-website` and upload all files while keeping the folder structure shown above.

## Security note
The app uses Python's `secrets` module for password generation. Avoid sharing generated passwords or using screenshots that reveal real passwords.
