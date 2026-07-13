# PetCare — Mobile App

Flutter client for the PetCare graduation project. Handles auth, pet profiles,
community posts, pet supplies, the lost-pet image search, and the chatbot UI.

## Features

- Email/password auth and user profiles via Firebase Auth
- Community feed (create/view posts) via Cloud Firestore
- Pet supplies browsing
- Lost-pet photo matching (`PetMatch.dart`) — calls [`ai-detection-service`](../ai-detection-service)
- AI chat assistant (`ChatBotPage.dart`) — calls [`chatbot-backend`](../chatbot-backend)

## Setup

1. Install [Flutter](https://docs.flutter.dev/get-started/install) (SDK `>=3.2.0`).
2. `flutter pub get`
3. Firebase: this app ships with a working Firebase config (`lib/firebase_options.dart`,
   `android/app/google-services.json`) pointing at the original project. To use your
   own Firebase project instead, run `flutterfire configure` and let it regenerate
   these files.
4. Point the app at your own backends by updating the base URLs in:
   - `lib/api_service.dart` (`baseUrl`) → your running `ai-detection-service`
   - `lib/ChatBotPage.dart` → your running `chatbot-backend`
5. Run: `flutter run`

## Notes

The original build used an [ngrok](https://ngrok.com) tunnel to expose the local
FastAPI service during development/demo — that URL is expired; replace it with your
own tunnel or a deployed backend URL.
