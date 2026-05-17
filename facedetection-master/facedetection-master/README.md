# Face Detection using OpenCV

This small project demonstrates face detection using OpenCV's Haar cascades.

Requirements
- Python 3.7+
- Install dependencies:

```bash
pip install -r requirements.txt
```

Scripts
- `detect_face_image.py`: Detect faces in a single image. Usage:

```bash
python detect_face_image.py path/to/image.jpg
```

If you omit the image argument, the script will look for `test.jpg` in the same folder.

- `detect_face_video.py`: Detect faces from webcam or a video file. Usage:

```bash
# Use webcam (default index 0)
python detect_face_video.py 0

# Or pass a video file path
python detect_face_video.py path/to/video.mp4
```

Both scripts default to using the included cascade file `haarcascade_frontalface_default.xml`.

Troubleshooting
- If you get `Image not found` or `Failed to open video source`, confirm the file path or webcam index.
- If OpenCV GUI windows don't appear on your environment (e.g., remote servers), run on a local machine with display support.

Feel free to ask me to add features or adjust detection parameters.