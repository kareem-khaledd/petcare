# PetCare

Graduation project: a mobile app that helps pet owners find lost pets, chat with an
AI assistant, and browse pet supplies/community posts.

The system has three independent parts that talk to each other over HTTP:

| Part | Folder | Stack |
|---|---|---|
| Mobile app (UI) | [`mobile-app/`](mobile-app) | Flutter, Firebase Auth/Firestore |
| Conversational chatbot | [`chatbot-backend/`](chatbot-backend) | Rasa NLU + Flask |
| Lost-pet image matching | [`ai-detection-service/`](ai-detection-service) | FastAPI, YOLOv4, CNN classifier, Roboflow |

## Architecture

```
Flutter app
   |-- ChatBotPage.dart  -->  chatbot-backend (Rasa + Flask, port 3000/5005)
   |-- PetMatch.dart      -->  ai-detection-service (FastAPI, port 8000)  --> Roboflow API
   `-- Firebase Auth / Firestore (users, posts, pets)
```

The `ai-detection-service` is the core CV/ML piece: it detects a cat/dog in an
uploaded photo (YOLOv4), classifies the species (custom CNN), aligns the face using
predicted eye landmarks, and compares it against a database of pet photos to return
the closest visual matches — used to help reunite lost pets with their owners.

## Setup

Each part has its own README with setup steps: [mobile-app](mobile-app/README.md),
[chatbot-backend](chatbot-backend/README.md), [ai-detection-service](ai-detection-service/README.md).

## Notes

- Large trained-model binaries are not committed to this repo (see each service's
  README for download links). Only the most recent Rasa model is kept for size reasons.
- Firebase client config keys in `mobile-app/` are public by design (client-side app
  identifiers, not secrets) — see [Firebase's own docs](https://firebase.google.com/docs/projects/api-keys).
  Any third-party service keys (e.g. Roboflow) are passed via environment variables,
  never committed.
