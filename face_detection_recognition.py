"""
CodSoft AI Internship - Task 5: Face Detection and Recognition

Detects faces with OpenCV Haar cascades and recognizes enrolled people
using the LBPH face recognizer from opencv-contrib-python.

Dataset format:
dataset/
  Alice/
    1.jpg
    2.jpg
  Bob/
    1.jpg
    2.jpg

Use clear, front-facing images. This demo processes images locally.
"""

import argparse
import json
from pathlib import Path

import cv2
import numpy as np


BASE_DIR = Path(__file__).parent
DATASET_DIR = BASE_DIR / "dataset"
MODEL_PATH = BASE_DIR / "face_model.yml"
LABELS_PATH = BASE_DIR / "labels.json"
FACE_SIZE = (200, 200)
CONFIDENCE_THRESHOLD = 70.0


def get_detector():
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    detector = cv2.CascadeClassifier(cascade_path)
    if detector.empty():
        raise RuntimeError("Could not load OpenCV Haar face detector.")
    return detector


def detect_faces(gray_image):
    detector = get_detector()
    return detector.detectMultiScale(
        gray_image, scaleFactor=1.1, minNeighbors=5, minSize=(40, 40)
    )


def train_model():
    if not hasattr(cv2, "face"):
        raise RuntimeError(
            "LBPH recognizer is unavailable. Install opencv-contrib-python "
            "instead of opencv-python: pip install opencv-contrib-python"
        )

    if not DATASET_DIR.exists():
        raise FileNotFoundError(f"Create the dataset folder: {DATASET_DIR}")

    detector = get_detector()
    faces = []
    labels = []
    label_names = {}
    next_label = 0
    valid_extensions = {".jpg", ".jpeg", ".png", ".bmp"}

    person_folders = sorted(p for p in DATASET_DIR.iterdir() if p.is_dir())
    for person_folder in person_folders:
        image_paths = [
            p for p in person_folder.iterdir()
            if p.is_file() and p.suffix.lower() in valid_extensions
        ]
        if not image_paths:
            continue

        label_names[str(next_label)] = person_folder.name
        for image_path in image_paths:
            image = cv2.imread(str(image_path))
            if image is None:
                print(f"Skipping unreadable image: {image_path}")
                continue

            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            detected = detect_faces(gray)
            if len(detected) == 0:
                print(f"No face found in: {image_path}")
                continue

            # Use the largest detected face in each training image.
            x, y, w, h = max(detected, key=lambda box: box[2] * box[3])
            face = gray[y:y + h, x:x + w]
            face = cv2.resize(face, FACE_SIZE)
            faces.append(face)
            labels.append(next_label)

        next_label += 1

    if not faces:
        raise RuntimeError(
            "No training faces found. Add clear face photos inside "
            "dataset/PersonName/ folders and run training again."
        )

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.train(faces, np.array(labels, dtype=np.int32))
    recognizer.save(str(MODEL_PATH))
    LABELS_PATH.write_text(json.dumps(label_names, indent=2), encoding="utf-8")
    print(f"Training complete. Trained with {len(faces)} face image(s).")
    print(f"Saved model to: {MODEL_PATH.name}")


def recognize_image(image_path, output_path):
    if not MODEL_PATH.exists() or not LABELS_PATH.exists():
        raise FileNotFoundError("Model not found. Run with --train first.")

    image = cv2.imread(str(image_path))
    if image is None:
        raise ValueError(f"Could not read image: {image_path}")

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read(str(MODEL_PATH))
    labels = json.loads(LABELS_PATH.read_text(encoding="utf-8"))

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    detected_faces = detect_faces(gray)

    if len(detected_faces) == 0:
        print("No faces detected.")
    for (x, y, w, h) in detected_faces:
        face = cv2.resize(gray[y:y + h, x:x + w], FACE_SIZE)
        predicted_label, confidence = recognizer.predict(face)

        # For LBPH, lower confidence is a closer match.
        if confidence <= CONFIDENCE_THRESHOLD:
            name = labels.get(str(predicted_label), "Unknown")
        else:
            name = "Unknown"

        text = f"{name} ({confidence:.1f})"
        cv2.rectangle(image, (x, y), (x + w, y + h), (0, 200, 0), 2)
        cv2.putText(
            image, text, (x, max(25, y - 10)),
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 200, 0), 2
        )
        print(f"Detected: {name} | LBPH confidence: {confidence:.1f}")

    destination = Path(output_path)
    if not cv2.imwrite(str(destination), image):
        raise RuntimeError(f"Could not save output image: {destination}")
    print(f"Annotated image saved to: {destination}")


def main():
    parser = argparse.ArgumentParser(
        description="Detect faces and recognize enrolled people in an image."
    )
    parser.add_argument("--train", action="store_true", help="Train using dataset/ folders")
    parser.add_argument("--image", help="Image file to detect and recognize")
    parser.add_argument("--output", default="output.jpg", help="Output image filename")
    args = parser.parse_args()

    try:
        if args.train:
            train_model()
        elif args.image:
            recognize_image(args.image, args.output)
        else:
            parser.print_help()
            print("\nFirst add training photos and run: python face_detection_recognition.py --train")
    except (FileNotFoundError, RuntimeError, ValueError) as error:
        print(f"\nError: {error}")


if __name__ == "__main__":
    main()
