import argparse
import os
import cv2


def detect_in_video(source, cascade_path):
    # If cascade not found at provided path, try relative to this script's directory
    if not os.path.exists(cascade_path):
        script_dir = os.path.dirname(__file__)
        alt = os.path.join(script_dir, cascade_path)
        if os.path.exists(alt):
            cascade_path = alt
        else:
            print(f"Cascade not found: {cascade_path}")
            return 1

    face_cascade = cv2.CascadeClassifier(cascade_path)

    # decide if source is integer (webcam) or file
    try:
        src = int(source)
    except Exception:
        src = source

    cap = cv2.VideoCapture(src)
    if not cap.isOpened():
        print(f"Failed to open video source: {source}")
        return 1

    while True:
        ret, frame = cap.read()
        if not ret or frame is None:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5,
                                              minSize=(30, 30))

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

        cv2.imshow('Video - press ESC to exit', frame)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()
    return 0


def main():
    parser = argparse.ArgumentParser(description='Detect faces in video or webcam')
    parser.add_argument('source', nargs='?', default='0',
                        help='Video source: webcam index (0) or path to video file')
    parser.add_argument('--cascade', default='haarcascade_frontalface_default.xml',
                        help='Path to haarcascade xml file')
    args = parser.parse_args()

    exit_code = detect_in_video(args.source, args.cascade)
    raise SystemExit(exit_code)


if __name__ == '__main__':
    main()