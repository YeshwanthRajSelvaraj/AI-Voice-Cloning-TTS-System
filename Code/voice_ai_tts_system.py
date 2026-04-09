"""Local CLI for AI text-to-speech and voice cloning using Coqui TTS."""

from __future__ import annotations

import argparse
from pathlib import Path

from TTS.api import TTS

AI_MODEL = "tts_models/en/ljspeech/tacotron2-DDC"
CLONE_MODEL = "tts_models/multilingual/multi-dataset/xtts_v2"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate AI speech or cloned speech from a reference voice sample."
    )
    parser.add_argument(
        "--mode",
        choices=["ai", "clone", "interactive"],
        default="interactive",
        help="Run in AI mode, cloning mode, or interactive prompt mode.",
    )
    parser.add_argument("--text", help="Text to synthesize.")
    parser.add_argument(
        "--speaker-wav",
        dest="speaker_wav",
        help="Path to reference voice file (.wav recommended) for clone mode.",
    )
    parser.add_argument(
        "--output",
        default="output.wav",
        help="Output file path for generated speech.",
    )
    parser.add_argument(
        "--language",
        default="en",
        help="Language code for clone mode (default: en).",
    )
    parser.add_argument(
        "--gpu",
        action="store_true",
        help="Use GPU if available.",
    )
    return parser


def ensure_parent_dir(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def generate_ai_voice(text: str, output_path: Path, use_gpu: bool) -> None:
    print("Loading AI voice model...")
    tts = TTS(AI_MODEL, progress_bar=False, gpu=use_gpu)
    print("Generating AI voice audio...")
    tts.tts_to_file(text=text, file_path=str(output_path))
    print(f"Saved: {output_path}")


def generate_cloned_voice(
    text: str, speaker_wav: Path, output_path: Path, language: str, use_gpu: bool
) -> None:
    if not speaker_wav.exists():
        raise FileNotFoundError(f"Reference audio file not found: {speaker_wav}")

    print("Loading voice cloning model...")
    tts = TTS(CLONE_MODEL, progress_bar=False, gpu=use_gpu)
    print("Generating cloned voice audio...")
    tts.tts_to_file(
        text=text,
        speaker_wav=str(speaker_wav),
        language=language,
        file_path=str(output_path),
    )
    print(f"Saved: {output_path}")


def run_interactive(use_gpu: bool) -> None:
    print("VOICE CLONING ASSISTANT")
    print("-----------------------")
    choice = input("Type 1 for AI voice, 2 for cloned voice: ").strip()

    if choice == "1":
        text = input("Enter text for AI voice: ").strip()
        output = Path(input("Output file path [output_ai_voice.wav]: ").strip() or "output_ai_voice.wav")
        ensure_parent_dir(output)
        generate_ai_voice(text=text, output_path=output, use_gpu=use_gpu)
        return

    if choice == "2":
        text = input("Enter text to synthesize in cloned voice: ").strip()
        ref = Path(input("Enter reference voice file path (.wav recommended): ").strip())
        output = Path(
            input("Output file path [output_cloned_voice.wav]: ").strip() or "output_cloned_voice.wav"
        )
        language = input("Language code [en]: ").strip() or "en"
        ensure_parent_dir(output)
        generate_cloned_voice(
            text=text,
            speaker_wav=ref,
            output_path=output,
            language=language,
            use_gpu=use_gpu,
        )
        return

    raise ValueError("Invalid choice. Enter 1 or 2.")


def main() -> None:
    args = build_parser().parse_args()
    output_path = Path(args.output)
    ensure_parent_dir(output_path)

    if args.mode == "interactive":
        run_interactive(use_gpu=args.gpu)
        return

    if not args.text:
        raise ValueError("`--text` is required for non-interactive modes.")

    if args.mode == "ai":
        generate_ai_voice(text=args.text, output_path=output_path, use_gpu=args.gpu)
        return

    if not args.speaker_wav:
        raise ValueError("`--speaker-wav` is required for clone mode.")

    generate_cloned_voice(
        text=args.text,
        speaker_wav=Path(args.speaker_wav),
        output_path=output_path,
        language=args.language,
        use_gpu=args.gpu,
    )


if __name__ == "__main__":
    main()