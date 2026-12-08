# Task 5 – Face Detection and Recognition

**CodSoft Artificial Intelligence Internship**

## Project description
This learning project detects faces in an image using OpenCV's Haar Cascade detector. It can also recognize people enrolled in a local training dataset using the LBPH face recognizer supplied by `opencv-contrib-python`.

## Features
- Detects faces in an image.
- Trains an LBPH recognizer using labeled local face images.
- Predicts a known person's label or returns `Unknown`.
- Saves an output image with face boxes and labels.

## Technologies
- Python
- OpenCV Haar Cascade
- LBPH face recognition
- NumPy

## Project files
```text
Task5_FaceDetection_Recognition/
├── face_detection_recognition.py
├── requirements.txt
├── README.md
└── dataset/
    └── ADD_PERSON_FOLDERS_HERE/
```

## Installation
Use Python 3.9 or later. In a terminal opened in this folder, run:

```bash
pip install -r requirements.txt
```

**Important:** Install `opencv-contrib-python`, not the regular `opencv-python` package, because the LBPH recognizer is part of the contrib package. If both packages are already installed and cause a conflict, uninstall both and reinstall only the contrib package.

## Prepare the training dataset
Create one folder for each person inside `dataset/`, and place several clear images of that person in their folder:

```text
dataset/
├── Alice/
│   ├── 1.jpg
│   ├── 2.jpg
│   └── 3.jpg
└── Bob/
    ├── 1.jpg
    ├── 2.jpg
    └── 3.jpg
```

Use images you have permission to use. For a more reliable classroom demo, add multiple clear, front-facing images per person with reasonable lighting. The project does not include anyone's face photos.

## Train the recognizer
```bash
python face_detection_recognition.py --train
```

This creates `face_model.yml` and `labels.json` locally.

## Detect and recognize a test image
```bash
python face_detection_recognition.py --image test.jpg
```

The annotated result is saved as `output.jpg` by default. To choose another output name:

```bash
python face_detection_recognition.py --image test.jpg --output result.jpg
```

## How it works
1. OpenCV loads the input image and converts it to grayscale.
2. Haar Cascade detects face regions.
3. During training, the largest detected face in each training image is resized and used to train LBPH.
4. During prediction, LBPH compares each detected face with the trained examples.
5. The program labels a face with a known folder name or `Unknown`, then saves the annotated image.

## Limitations and responsible use
This is an educational prototype, not a secure identity-verification system. Accuracy depends on image quality, lighting, pose and the training examples. LBPH confidence is not a probability. Do not use this project for surveillance, access decisions, or other high-impact purposes. Get permission before collecting or processing anyone's face images, and keep the dataset private.

## Internship task
**Task 5: Face Detection and Recognition** – Develop an AI application that detects and recognizes faces in images or videos using a face detector such as Haar cascades and an optional recognition method.

## Author
Praniti Choudhary
