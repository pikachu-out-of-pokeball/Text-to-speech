# 🔊 Text to Speech

Type a line of text and get it read aloud as an audio file, using Google's Text-to-Speech (via the `gTTS` library).

## Known limitation
`gTTS` is not an official Google API — it uses the same backend as Google Translate's website. It's free and requires no API key, but can occasionally be rate-limited or blocked by Google, especially from shared cloud server IPs. If this happens after deploying, we'll switch to an alternative TTS library.

## 🚀 Run Locally

### 1. Clone Repo

```bash
git clone https://github.com/pikachu-out-of-pokeball/text-to-speech.git
cd text-to-speech
```

### 2. Create a virtual environment

```bash
python -m venv venv
venv\Scripts\activate    # Windows
source venv/bin/activate # Mac/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run app.py
```

No training step needed — this app calls Google's TTS service directly, no model to train.

## 📦 Live App

🔗 **Live App:** [Click here to open](https://text-to-speech-zrmmif2j9d53mtb4wvr3yk.streamlit.app/)
