"""QR Code Demo Program."""

import argparse
import pathlib

# Install the following two packages with pip!
# cv2 is from the opencv-python package. It's used to read QR codes.
import cv2  # pip install opencv-python
# segno is used to create QR codes.
import segno  # pip install segno


def create_code(qr_text: str, filename: pathlib.Path) -> None:
    """Create a QR code and save it to a PNG file."""
    # Whatever text is contained in the qr_text variable will be encoded into
    #   the QR code.
    qr_code = segno.make_qr(qr_text)

    # Save the AR code to a file. The scale parameter controls the size of the
    #   image. The default scale is 1, which results in a pretty small QR code.
    qr_code.save(str(filename), scale=10)


def read_code() -> None:
    """Read a QR code and print its content."""
    # The next line gets video data from an installed web camera. The integer
    #   0 that's passed to VideoCapture tells OpenCV to capture video from the
    #   first webcam (front-facing) installed on my computer. I expect that
    # replacing the 0 with a 1 would get video from the rear-facing camera.
    vcap = cv2.VideoCapture(0)

    # Now we create a QR code detection object.
    detector = cv2.QRCodeDetector()

    # We haven't read any QR codes yet, so qr_data is None.
    qr_data = None

    # Start an infinite loop, so OpenCV will continuously scan the video feed
    #   from the webcamera for a QR code.
    while True:
        # Get the video frame from the webcam.
        _, img = vcap.read()

        # Open a window and display the video frame. "QRCODEscanner" will be the
        #   window title.
        cv2.imshow("QRCODEscanner", img)


        # Look for a QR code in the webcam video frame. If no QR code is
        #   detected, data will be an empty string and bbox and straight_code
        #   wil be None.
        # If a QR code IS detected, data will contain the text data that is
        #   embedded in the QR code. bbox ill contain the coordinates of the
        #   QR code within the video frame (as a numpy array) and straight_code
        #   will contain a binarized version of the QR code, as a numpy array.
        #   This program doesn't use the bbox or straight_code values.
        data, bbox, straight_code = detector.detectAndDecode(img)

        # The data string will evaluate to True if it's anything other than an
        #   empty string. So this if statement will break us out of the while
        #   loop once a QR code is detected.
        if data:
            qr_data = data
            break

        # Exit the infinite read loop if the user presses the q key.  The value of
        #   50 that's passed to the waitKey function tells OpenCV to stop and
        #   wait 50 milliseconds for a key press. OpenCV won't see the key
        #   press if the wait time is too short.
        wait_key = cv2.waitKey(50)
        if wait_key in [ord("q"), ord("Q")]:
            break

    # Release the video feed.
    vcap.release()
    # Destroy the QRCODEscanner window.
    cv2.destroyAllWindows()

    # Print out the results.
    if qr_data is None:
        print("=== QR Read Canceled by User ===")
    else:
        print("=== QR Code Detected ===")
        print("QR Code Content:", qr_data)


def create_command_line_parser() -> argparse.ArgumentParser:
    """Read and parse command line arguments.
    
    To create a QR code:
        python main.py create "text-to-embed-in-qr-code" filename.png

    To read a QR code:
        python main.py read

    Press q to quit the read program.
    """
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

    




