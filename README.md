# AI Voice Cloning TTS System

A text-to-speech and voice cloning project built with Python and Coqui TTS.  
This project demonstrates:

- AI-generated speech from text using a pretrained English TTS model.
- Voice cloning from a user-provided audio sample using XTTS v2.
- A simple interactive workflow originally developed in Google Colab.

## Features

- **AI Voice Mode**: Convert typed text into natural-sounding speech.
- **Voice Cloning Mode**: Generate speech in a cloned voice using a reference `.wav` or `.mp3` sample.
- **Notebook + Script**: Includes both `.ipynb` and `.py` versions.

## Project Structure

```text
AI-Voice-Cloning-TTS-System/
|-- Code/
|   |-- Voice_AI_TTS_System.ipynb
|   `-- voice_ai_tts_system.py
|-- Original Speech Sample/
|   `-- (reference voice sample files)
|-- AI Cloned Voice Output/
|   `-- (generated audio outputs)
|-- Report/
|   `-- (project report/documentation)
|-- requirements.txt
|-- .gitignore
`-- README.md
```

## Tech Stack

- Python 3.9+
- [Coqui TTS](https://github.com/coqui-ai/TTS)
- [gTTS](https://pypi.org/project/gTTS/)
- Google Colab utilities (for upload/playback in notebook flow)

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/PavithraNagarajan07/AI-Voice-Cloning-TTS-System.git
   cd AI-Voice-Cloning-TTS-System
   ```

2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the Python script:

```bash
python "Code/voice_ai_tts_system.py"
```

When prompted:
- Enter `1` for default AI voice generation.
- Enter `2` for voice cloning with a reference audio file.

> Note: The current script contains notebook-style commands intended for Colab.  
> For local runtime, use the notebook or adapt those commands to standard Python/pip execution.

## Output

- AI voice output is saved as: `output_ai_voice.wav`
- Cloned voice output is saved as: `output_cloned_voice.wav`

## Future Improvements

- Refactor notebook-style script into production-ready Python modules.
- Add CLI arguments for non-interactive usage.
- Add automated tests and quality checks.
- Add a lightweight web UI (e.g., Streamlit or Gradio).

## Author

Maintained by **Pavithra Nagarajan**.
