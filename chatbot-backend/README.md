# PetCare — Chatbot Backend

Rasa-based conversational assistant for pet care questions, with a small Flask
app that bridges the Flutter app's chat UI to the Rasa server.

## Stack

- [Rasa](https://rasa.com/) — intent classification, dialogue management (`data/`, `domain.yml`, `config.yml`)
- Rasa custom actions (`actions/actions.py`)
- Flask (`app.py`) — REST bridge consumed by `ChatBotPage.dart` in the mobile app

## Setup

```bash
python -m venv venv
venv\Scripts\activate        # or `source venv/bin/activate` on macOS/Linux
pip install -r requirements.txt
```

Only the latest trained model is kept in `models/` to keep the repo small. To train
a fresh one instead:

```bash
rasa train
```

## Running

Three processes, in separate terminals:

```bash
rasa run actions                                   # custom actions server (port 5055)
rasa run --enable-api --cors "*" --port 5005        # Rasa server (port 5005)
python app.py                                       # Flask bridge (port 3000)
```

The Flutter app talks to the Flask bridge at `http://<host>:3000`.
