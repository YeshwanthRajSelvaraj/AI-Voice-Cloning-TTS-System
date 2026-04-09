# AI Voice Cloning TTS System

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Coqui TTS](https://img.shields.io/badge/TTS-Coqui-orange)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

A Python-based voice synthesis project that supports:
- standard AI text-to-speech generation
- multilingual voice cloning from a reference sample

This repository includes both implementation code and project artifacts (sample inputs, outputs, and report).

## Key Features

- **AI TTS Mode**: Generate natural speech from text with Coqui pretrained model.
- **Voice Cloning Mode**: Clone voice style using a reference audio sample.
- **CLI + Interactive Flow**: Use command-line arguments or guided prompt mode.
- **Structured Repository**: Organized folders for source code, samples, outputs, and report.

## Project Structure

```text
AI-Voice-Cloning-TTS-System/
|-- AI Cloned Voice Output/
|   |-- Cloned_Voice_MP3_Files/
|   `-- Cloned_Voice_WAV_Files/
|-- Code/
|   |-- Voice_AI_TTS_System.ipynb
|   `-- voice_ai_tts_system.py
|-- Original Speech Sample/
|   `-- Original Audio Sample.mp4
|-- Report/
|   `-- TTS_VoiceCloning_ProjectReport.pdf
|-- .gitignore
|-- CONTRIBUTING.md
|-- LICENSE
|-- README.md
`-- requirements.txt
```

## Tech Stack

- Python 3.9+
- [Coqui TTS](https://github.com/coqui-ai/TTS)

## Getting Started

1. Clone the repository:
   ```bash
   git clone https://github.com/PavithraNagarajan07/AI-Voice-Cloning-TTS-System.git
   cd AI-Voice-Cloning-TTS-System
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### 1) Interactive mode
```bash
python "Code/voice_ai_tts_system.py"
```

### 2) AI TTS mode (non-interactive)
```bash
python "Code/voice_ai_tts_system.py" --mode ai --text "Hello from AI TTS" --output "output_ai_voice.wav"
```

### 3) Voice cloning mode (non-interactive)
```bash
python "Code/voice_ai_tts_system.py" --mode clone --text "This is my cloned voice" --speaker-wav "path/to/reference.wav" --output "output_cloned_voice.wav" --language en
```

### Optional GPU flag
Add `--gpu` to enable GPU inference when available.

## Outputs

- AI mode default output: `output_ai_voice.wav`
- Clone mode default output: `output_cloned_voice.wav`

## Roadmap

- Add automated tests for core generation flows.
- Add configuration file support for model selection.
- Add a simple web interface (Streamlit/Gradio).
- Add CI checks for formatting and linting.

## Contributing

Contributions are welcome. Please read `CONTRIBUTING.md` before opening pull requests.

## License

This project is licensed under the MIT License. See `LICENSE` for details.

## Author

**Pavithra Nagarajan**
