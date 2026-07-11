# QR Code Generator & Scanner

A desktop Python application for creating QR codes and reading them from image files or a live webcam feed. Its graphical interface also provides QR previews, a session history, link opening, and email sharing for generated codes.

## Features

- Generate QR codes from text or URLs.
- Save generated QR codes as PNG files and preview them in the application.
- Scan QR codes from PNG, JPG, JPEG, and BMP image files.
- Scan QR codes in real time with the default webcam.
- Open decoded HTTP or HTTPS links in the default browser.
- Keep the ten most recent generated or decoded values during the current session.
- Send the most recently generated QR code by email.

## Technologies

- Python
- Tkinter for the desktop interface
- OpenCV for QR detection and webcam capture
- `qrcode` for QR-code creation
- Pillow for image preview handling
- `smtplib` and `email` for email delivery

## Project Structure

```text
.
├── main.py
├── ui_app.py
├── qr_tools.py
├── history_manager.py
├── email_sender.py
├── requirements.txt
└── README.md
```

## File Overview

| File | Purpose |
| --- | --- |
| `main.py` | Creates the Tkinter window and starts the application. |
| `ui_app.py` | Builds the interface and coordinates user actions. |
| `qr_tools.py` | Generates QR images and decodes QR data from files or a webcam. |
| `history_manager.py` | Manages the in-memory session history. |
| `email_sender.py` | Sends the generated QR image as an email attachment. |
| `requirements.txt` | Lists the required third-party Python packages. |

## Installation

1. Clone the repository and open the project directory.
2. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

3. Activate it:

   ```bash
   # macOS/Linux
   source .venv/bin/activate

   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   ```

4. Install the project dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Run the Application

From the project root, run:

```bash
python main.py
```

## Usage

### QR Generation

1. Enter text or a URL in the **Text / Link** field.
2. Select **Generate QR**.
3. Choose a destination and filename in the save dialog.
4. The saved PNG is shown in the application preview and added to session history.

### Image Scanning

1. Select **Scan QR**.
2. Choose a supported image file (`.png`, `.jpg`, `.jpeg`, or `.bmp`).
3. When a QR code is detected, its content is placed in the text field, displayed in a dialog, and added to history.

### Webcam Scanning

1. Select **Open Camera** and allow camera access if prompted by the operating system.
2. Hold a QR code in front of the default camera.
3. The scan completes automatically when a code is detected. Press `q` in the camera window to stop without decoding a code.

## Screenshots

### Main Interface

![Main application interface](screenshots/main-interface.png)

### QR Generation

![QR generation workflow](screenshots/qr-generation.png)

### Image Scanning

![Image scanning workflow](screenshots/image-scanning.png)

### Webcam Scanning

![Webcam scanning workflow](screenshots/webcam-scanning.png)

### Session History

![Session history](screenshots/session-history.png)

## Application Architecture

```text
main.py
   │
   ▼
ui_app.py (QrApp: interface and interaction flow)
   ├── qr_tools.py (generate, image decode, webcam decode)
   ├── history_manager.py (in-memory history)
   └── email_sender.py (QR attachment delivery)
```

`QrApp` is the application coordinator: it receives interface events, calls the focused service module, updates the UI, and records successful generated or decoded values in history.

## Current Limitations

- History is held only in memory and is cleared when the application closes.
- Webcam scanning uses camera index `0` only.
- The scanner handles one decoded QR code at a time.
- Image scanning is limited to the file formats shown in the selection dialog.
- Email delivery is limited to the most recently generated QR image.

## Future Improvements

- Persist history between sessions.
- Let users select an available camera.
- Add support for batch and multi-code scanning.
- Provide configurable QR appearance options, such as size and error correction.
- Add copy-to-clipboard and export options for decoded content.
- Improve validation and user feedback for email delivery.

## Learning Outcomes

- Building a modular desktop application with Tkinter.
- Generating QR codes and processing images in Python.
- Detecting QR codes from static images and real-time video.
- Connecting GUI events to reusable application services.
- Managing session state and working with file dialogs.
- Sending files as email attachments.

## Author

**Alin-Andrei Bărbuceanu**

- GitHub: [github.com/andreibarbuceanu](https://github.com/andreibarbuceanu)
- LinkedIn: [alin-andrei-barbuceanu](https://www.linkedin.com/in/alin-andrei-barbuceanu/)
