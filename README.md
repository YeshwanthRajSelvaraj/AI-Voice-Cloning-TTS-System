# AI Voice Cloning & TTS System

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Coqui TTS](https://img.shields.io/badge/TTS-Coqui-orange)
![License](https://img.shields.io/badge/License-MIT-green.svg)

**Text-to-speech (TTS) and speaker-style voice cloning** using [Coqui TTS](https://github.com/coqui-ai/TTS).
Generate natural speech from text, or synthesize new speech in a voice similar to a short reference recording.

---

## Overview

| Capability | Description |
|------------|-------------|
| **AI TTS** | Pretrained English model for clear speech from plain text. |
| **Voice cloning** | Multilingual XTTS-style cloning from a reference `.wav` (or compatible audio). |
| **Workflows** | **CLI** (scriptable) and **interactive** prompts for quick experiments. |

This repository includes source code (`Code/`), sample assets, generated demo outputs, and a project report (`Report/`).

---

## Repository layout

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

---

## Tech stack

- **Python** 3.9+
- **Coqui TTS** — pretrained TTS and XTTS-style cloning APIs

---

## Prerequisites

- Python 3.11 in an isolated environment
- Sufficient disk space for model downloads (first run may download large checkpoints)
- Optional: NVIDIA GPU + CUDA for faster inference (`--gpu`)

---

## Installation

1. **Clone** this repository:

   ```bash
   git clone https://github.com/YeshwanthRajSelvaraj/AI-Voice-Cloning-TTS-System.git
   cd AI-Voice-Cloning-TTS-System
   ```

2. **Create a virtual environment** (recommended):

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

---

## Smoke check

After installation, run `python Code/voice_ai_tts_system.py --help`. Start with AI mode and a short sentence. Confirm that the requested WAV file is created and audible. The initial model download requires network access and disk space. Use only recordings you own or have permission to synthesize.

```mermaid
flowchart LR
    Arguments[CLI arguments] --> Mode{Mode}
    Mode -->|ai| Standard[Tacotron2 DDC]
    Mode -->|clone| Multi[XTTS v2]
    Reference[Authorized speaker WAV] --> Multi
    Standard --> Audio[Output WAV]
    Multi --> Audio
```

## Usage

### Interactive mode

```bash
python "Code/voice_ai_tts_system.py"
```

Follow the prompts: choose AI voice or cloning, then paths and text as requested.

### AI TTS (non-interactive)

```bash
python "Code/voice_ai_tts_system.py" --mode ai --text "Hello from AI TTS" --output "output_ai_voice.wav"
```

### Voice cloning (non-interactive)

Use a clear reference recording (`.wav` recommended):

```bash
python "Code/voice_ai_tts_system.py" --mode clone --text "This is my cloned voice" --speaker-wav "path/to/reference.wav" --output "output_cloned_voice.wav" --language en
```

### GPU

Append `--gpu` if you want the library to use a GPU when available.

---

## Outputs

| Mode | Typical output file |
|------|---------------------|
| AI TTS | `output_ai_voice.wav` (or path passed to `--output`) |
| Clone | `output_cloned_voice.wav` (or path passed to `--output`) |

---

## Roadmap

- Automated tests for CLI flows
- Config file for model and language defaults
- Optional web UI (e.g. Streamlit or Gradio)
- CI for lint/format checks

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for branch workflow and PR expectations.

---

## License

This project is released under the **MIT License**. See [LICENSE](LICENSE).

---

## Author

**Yeshwanth Raj Selvaraj** · [GitHub @YeshwanthRajSelvaraj](https://github.com/YeshwanthRajSelvaraj)

---

If you find this project useful, please consider giving it a ⭐ star!
