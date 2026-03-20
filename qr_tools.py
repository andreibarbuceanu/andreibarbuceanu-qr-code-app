import cv2
import qrcode


def generate_qr_to_file(text: str, file_path: str):
    img = qrcode.make(text)
    img.save(file_path)


def decode_qr_from_image_file(image_path: str) -> str:
    img = cv2.imread(image_path)
    if img is None:
        return ""

    detector = cv2.QRCodeDetector()
    decoded_text, points, _ = detector.detectAndDecode(img) #returneaza text,coordonate,imagine procesata
    return (decoded_text or "").strip()


def scan_qr_from_camera(camera_index=0, exit_key="q", pause_ms_after_found=700) -> str:
    detector = cv2.QRCodeDetector()
    cap = cv2.VideoCapture(camera_index)

    if not cap.isOpened():
        return ""

    found_text = ""

    while True:
        ok, frame = cap.read()
        if not ok:
            break

        text, points, _ = detector.detectAndDecode(frame)

        if text:
            found_text = (text or "").strip()
            cv2.imshow("Scan QR Camera", frame)
            cv2.waitKey(pause_ms_after_found)
            break

        cv2.imshow("Scan QR Camera", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord(exit_key):
            break

    cap.release()
    cv2.destroyAllWindows()
    return found_text
