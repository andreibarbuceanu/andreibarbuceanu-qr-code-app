import smtplib
from email.message import EmailMessage


def send_qr_email(
    sender_email: str,
    sender_password: str,
    receiver_email: str,
    attachment_path: str,
    subject: str = "Codul tau QR",
    body: str = "Am atasat codul QR.",
):
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg.set_content(body)

    with open(attachment_path, "rb") as f:
        img_data = f.read()

    msg.add_attachment(img_data, maintype="image", subtype="png", filename="qr.png")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender_email, sender_password)
        smtp.send_message(msg)
