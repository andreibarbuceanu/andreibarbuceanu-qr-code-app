QR Code Generator & Scanner

Overview

This project is a desktop application built with Python that allows users to generate and scan QR codes through a simple graphical interface.

The app supports QR code generation from custom text or links, scanning QR codes from image files or a webcam, opening detected links in the browser, keeping a session history, and sending generated QR codes by email.

Features
	•	Generate QR codes from custom text or links
	•	Save generated QR codes as PNG files
	•	Preview generated QR codes inside the application
	•	Scan QR codes from image files
	•	Scan QR codes in real time using the webcam
	•	Open detected links directly in the browser
	•	Keep a history of generated and scanned entries
	•	Send generated QR codes by email

Technologies Used
	•	Python
	•	Tkinter
	•	OpenCV
	•	qrcode
	•	Pillow
	•	smtplib

Project Structure
	•	main.py – application entry point
	•	ui_app.py – graphical user interface and user interactions
	•	qr_tools.py – QR generation and scanning logic
	•	history_manager.py – history handling
	•	email_sender.py – email sending functionality

How to Run
	1.	Create and activate a virtual environment
	2.	Install dependencies:

pip install -r requirements.txt
	3.	Run the application:

python main.py

What I Learned
	•	Building GUI applications with Tkinter
	•	Image processing and QR detection with OpenCV
	•	Structuring a modular Python project
	•	Real-time webcam interaction
	•	File handling and sending emails with attachments

Notes

For security reasons, email credentials should not be hardcoded in the source code. They should be entered at runtime or managed through environment variables.