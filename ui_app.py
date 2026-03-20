import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from PIL import Image, ImageTk
import webbrowser

from history_manager import HistoryManager
from qr_tools import generate_qr_to_file, decode_qr_from_image_file, scan_qr_from_camera
from email_sender import send_qr_email


class QrApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("QR Generator & Scanner")
        self.root.geometry("720x420")

        self.last_saved_path = ""
        self.history = HistoryManager(max_history=10)

        self._build_ui()

    def _build_ui(self):
        left = tk.Frame(self.root)
        right = tk.Frame(self.root)

        left.grid(row=0, column=0, sticky="nsew", padx=12, pady=12)
        right.grid(row=0, column=1, sticky="nsew", padx=12, pady=12)

        self.root.grid_columnconfigure(0, weight=2)
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=1)

        tk.Label(left, text="Text / Link:").grid(row=0, column=0, sticky="w")

        self.text_entry = tk.Entry(left, width=50)
        self.text_entry.grid(row=1, column=0, sticky="we", pady=(6, 10))

        self.qr_label = tk.Label(left)
        self.qr_label.grid(row=2, column=0, pady=(4, 10))

        self.status_label = tk.Label(left, text="Status: Ready")
        self.status_label.grid(row=3, column=0, sticky="w", pady=(0, 10))

        btn_frame = tk.Frame(left)
        btn_frame.grid(row=4, column=0, sticky="we")
        btn_frame.grid_columnconfigure(0, weight=1)
        btn_frame.grid_columnconfigure(1, weight=1)

        tk.Button(btn_frame, text="Generate QR", command=self.generate_qr).grid(row=0, column=0, sticky="we", padx=(0, 6), pady=4)
        tk.Button(btn_frame, text="Scan QR", command=self.scan_qr_image).grid(row=0, column=1, sticky="we", padx=(6, 0), pady=4)

        tk.Button(btn_frame, text="Open Camera", command=self.scan_qr_camera).grid(row=1, column=0, sticky="we", padx=(0, 6), pady=4)
        tk.Button(btn_frame, text="Open Link", command=self.open_link).grid(row=1, column=1, sticky="we", padx=(6, 0), pady=4)

        tk.Button(btn_frame, text="Send Email", command=self.send_email).grid(row=2, column=0, columnspan=2, sticky="we", pady=6)

        tk.Label(right, text="History:").grid(row=0, column=0, sticky="w")
        self.history_listbox = tk.Listbox(right, width=30, height=18)
        self.history_listbox.grid(row=1, column=0, sticky="nsew", pady=(6, 0))
        right.grid_rowconfigure(1, weight=1)

        self.history_listbox.bind("<<ListboxSelect>>", self.on_history_select)

    def _add_to_history(self, text: str):
        self.history.add(text)
        self.history.refresh_listbox(self.history_listbox)

    def _show_qr_preview(self, file_path: str):
        img = Image.open(file_path)
        img = img.resize((250, 250))
        tk_img = ImageTk.PhotoImage(img)
        self.qr_label.configure(image=tk_img)
        self.qr_label.image = tk_img

    def generate_qr(self):
        text = self.text_entry.get().strip()
        if not text:
            messagebox.showwarning("Warning", "Please enter some text first.")
            return

        file_path = filedialog.asksaveasfilename(
            title="Save QR Code",
            defaultextension=".png",
            filetypes=[("PNG files", "*.png")],
        )
        if not file_path:
            return

        try:
            generate_qr_to_file(text, file_path)
            self.last_saved_path = file_path
            self._show_qr_preview(file_path)
            self._add_to_history(text)
            self.status_label.config(text=f"Status: Saved to {file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Error while generating/saving QR code:\n{e}")

    def scan_qr_image(self):
        image_path = filedialog.askopenfilename(
            title="Select an image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp")],
        )
        if not image_path:
            return

        try:
            decoded = decode_qr_from_image_file(image_path)
            if not decoded:
                messagebox.showinfo("Scan Result", "No QR code was found in the image.")
                return

            self.text_entry.delete(0, "end")
            self.text_entry.insert(0, decoded)
            self._add_to_history(decoded)
            self.status_label.config(text="Status: QR scanned from image")
            messagebox.showinfo("Scan Result", decoded)
        except Exception as e:
            messagebox.showerror("Error", f"Error while scanning:\n{e}")

    def scan_qr_camera(self):
        self.status_label.config(text="Status: Scanning camera...")
        try:
            decoded = scan_qr_from_camera(camera_index=0)
            if not decoded:
                self.status_label.config(text="Status: Camera stopped / no QR")
                return

            self.text_entry.delete(0, "end")
            self.text_entry.insert(0, decoded)
            self._add_to_history(decoded)
            self.status_label.config(text="Status: QR scanned from camera")
            messagebox.showinfo("Scan Result", decoded)
        except Exception as e:
            messagebox.showerror("Error", f"Camera error:\n{e}")

    def open_link(self):
        text = self.text_entry.get().strip()
        if text.startswith("http://") or text.startswith("https://"):
            webbrowser.open(text)
            self.status_label.config(text="Status: Opened link in browser")
        else:
            messagebox.showinfo("Info", "The text does not look like a valid link (http/https).")

    def on_history_select(self, event):
        if not self.history_listbox.curselection():
            return
        idx = self.history_listbox.curselection()[0]
        text = self.history.get_by_index(idx)
        if text is None:
            return
        self.text_entry.delete(0, "end")
        self.text_entry.insert(0, text)

    def send_email(self):
        if not self.last_saved_path:
            messagebox.showwarning("Warning", "You have not generated a QR code yet.")
            return

        receiver = simpledialog.askstring("Recipient Email", "Enter the recipient's email address:")
        if not receiver:
            return

        sender_email = "proiectpython53@gmail.com"
        sender_password = "ovgi ajrv lwhc wpqo"

        try:
            send_qr_email(
                sender_email=sender_email,
                sender_password=sender_password,
                receiver_email=receiver,
                attachment_path=self.last_saved_path,
            )
            self.status_label.config(text="Status: Email sent")
            messagebox.showinfo("Email", "Email sent successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Error while sending email:\n{e}")