"""QR Code Demo Program."""

import argparse
import pathlib

# cv2 is from the opencv-python package. It's used to read QR codes.
import cv2
# segno is used to create QR codes.
import segno


def create_code(qr_text: str, filename: pathlib.Path) -> None:
    """Create a QR code and save it to a PNG file."""
    qr_code = segno.make_qr(qr_text)
    qr_code.save(str(filename), scale=10)


def read_code() -> None:
    """Read a QR code and print its content."""
    vcap = cv2.VideoCapture(0)
    detector = cv2.QRCodeDetector()
    qr_data = None
    while True:
        # Exit read mode if user presses 'q'
        if cv2.waitKey(1) == ord("q"):
            break
        # Get and show the video stream from the webcam.
        _, img = vcap.read()
        cv2.imshow("QRCODEscanner", img)
        # Look for a QR code in the webcam video stream.
        data, bbox, _ = detector.detectAndDecode(img)
        if data:
            qr_data = data
            break
    vcap.release()
    cv2.destroyAllWindows()
    if qr_data is None:
        print("=== QR Read Canceled by User ===")
    else:
        print("=== QR Code Detected ===")
        print("QR Code Content:", qr_data)


def create_command_line_parser() -> argparse.ArgumentParser:
    """Read and parse command line arguments."""
    parser = argparse.ArgumentParser(
        prog="qrd",
        description="Create and read QR Codes."
    )
    subparsers = parser.add_subparsers()

    create_parser = subparsers.add_parser("create", help="Create a QR code.")
    create_parser.add_argument("text", help="Text to embed in QR code.")
    create_parser.add_argument(
        "filename",
        help="Path to file where QR code will be saved."
    )
    create_parser.set_defaults(cmd="create")

    read_parser = subparsers.add_parser("read", help="Read a QR code.")
    read_parser.set_defaults(cmd="read")
    return parser


if __name__ == "__main__":
    parser = create_command_line_parser()
    args = parser.parse_args()
    print(args)
    match args.cmd:
        case "create":
            create_code(args.text, args.filename)
        case "read":
            read_code()

    




