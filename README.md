# Desktop Notifier

A lightweight Python script that displays a personalized native desktop notification containing the current system username and timestamp using the `plyer` library.

**Author:** Aditya Gupta

---

## Features

- Automatically fetches the active OS username using `getpass.getuser()`.
- Captures and formats the current date and time as `DD-MM-YYYY HH-MM-SS`.
- Sends a cross-platform desktop notification with a custom title, message, app name, and 10-second timeout via `plyer.notification.notify()`.

---

## Project Structure

```text
desktop-notifier/
├── desktop_notifier.py  # Main Python script
├── requirements.txt     # Python dependency (plyer)
├── README.md            # Project overview and usage instructions
├── PROJECT_REPORT.pdf   # Formatted PDF project report
└── .gitignore           # Standard Python ignore rules
```

---

## Requirements

- Python 3.x
- `plyer`
- An OS environment with desktop notification support

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

```bash
python3 desktop_notifier.py
```

When executed in a supported GUI session, a desktop notification titled `hello Aditya, <username>` appears for 10 seconds with a personalized message and the current timestamp.

---

## Notes & Limitations

- Requires the third-party `plyer` package and an available OS notification backend (headless/SSH sessions without a GUI cannot display desktop pop-ups).
- On macOS, notification delivery may require additional system backend support or notification permissions.
- The greeting text (`hello Aditya, ...`) and message are currently hardcoded in the script.

---

## Author

**Aditya Gupta**
GitHub: [@adityagupta8136-create](https://github.com/adityagupta8136-create)
