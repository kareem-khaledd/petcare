# PetCare — AI Detection & Matching Service

FastAPI service used by the mobile app's "PetMatch" feature to help reunite lost
pets with their owners: given a photo, it detects the animal, classifies it as a
cat or dog, aligns the face, and returns the closest visual matches from a database
of known pet photos.

## Pipeline (`main.py`)

1. **Detection** — YOLOv4 (`yolov4.weights` + `yolov4.cfg`) locates the animal in the frame.
2. **Classification** — a custom CNN (`dog_vs_cat_classifier.h5`) labels it cat/dog.
3. **Face detection** — [Roboflow](https://roboflow.com) hosted model (`dog-and-cat-face-detection`) crops the face.
4. **Alignment** — a landmark model (`lmks_1.h5`) predicts eye positions and rotates/crops the face to a canonical pose.
5. **Matching** (`app.py`) — the aligned face is compared (Hamming distance) against
   precomputed features (`x_extracted.npy`) of a reference pet-photo database; the
   top-k closest matches are returned as base64 images via `POST /match`.

## Setup

```bash
python -m venv venv
venv\Scripts\activate        # or `source venv/bin/activate` on macOS/Linux
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in your own Roboflow API key
(get one free at [roboflow.com](https://roboflow.com)):

```bash
cp .env.example .env
```

### Large files not included in this repo

These are excluded for size; download them and place them in this folder:

| File | Size | Source |
|---|---|---|
| `yolov4.weights` | ~246 MB | [official YOLOv4 release](https://github.com/AlexeyAB/darknet/releases) |
| `x_extracted.npy` | ~1.5 GB | precomputed feature database — regenerate from your own pet-photo dataset, or ask the project owner for a copy |

`yolov4.cfg`, `coco.names`, and the trained `.h5` models are small enough to be
committed directly.

## Running

```bash
python app.py
```

Serves on `http://0.0.0.0:8000`. The mobile app's `ApiService.baseUrl` (in
`mobile-app/lib/api_service.dart`) must point here (directly, or via a tunnel
like ngrok for local demos).
