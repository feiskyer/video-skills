#!/usr/bin/env python3
"""Check narration provider environment variables without revealing secrets.

Usage:
    python3 check_env.py [azure|gemini|elevenlabs|all]
"""

import os
import sys

from dotenv import load_dotenv

ENV_FILE = os.path.expanduser("~/.narrate_video.env")
REQUIRED_VARS = {
    "azure": ["AZURE_SPEECH_KEY", "AZURE_SPEECH_REGION"],
    "gemini": ["GEMINI_API_KEY"],
    "elevenlabs": ["ELEVENLABS_API_KEY"],
}
OPTIONAL_VARS = {
    "azure": ["VOICE_NAME", "VOICE_EN_NAME"],
    "gemini": ["GEMINI_TTS_MODEL"],
    "elevenlabs": ["ELEVENLABS_VOICE_ID"],
}


def print_template(provider):
    print(f"  Create or update {ENV_FILE} with:")
    if provider in ("azure", "all"):
        print("  AZURE_SPEECH_KEY=your-key-here")
        print("  AZURE_SPEECH_REGION=your-region-here")
        print("  # VOICE_NAME=zh-CN-YunyangNeural")
        print("  # VOICE_EN_NAME=en-US-Jimmie:DragonHDFlashLatestNeural")
    if provider in ("gemini", "all"):
        print("  GEMINI_API_KEY=your-key-here")
        print("  # Optional override")
        print("  GEMINI_TTS_MODEL=gemini-3.1-flash-tts-preview")
    if provider in ("elevenlabs", "all"):
        print("  ELEVENLABS_API_KEY=your-key-here")
        print("  # ELEVENLABS_VOICE_ID=your-library-or-cloned-voice-id")


def check_provider(provider):
    ok = True
    print(f"[{provider}]")
    for var in REQUIRED_VARS[provider]:
        if os.environ.get(var):
            print(f"OK: {var} is set")
        else:
            print(f"MISSING: {var}")
            ok = False
    for var in OPTIONAL_VARS.get(provider, []):
        if os.environ.get(var):
            print(f"OK: {var} is set")
        else:
            print(f"INFO: {var} is not set (optional)")
    return ok


def check_env(provider):
    load_dotenv(ENV_FILE)
    ok = True
    providers = list(REQUIRED_VARS) if provider == "all" else [provider]
    for item in providers:
        provider_ok = check_provider(item)
        ok = ok and provider_ok
        if item != providers[-1]:
            print()

    if not ok:
        print_template(provider)
    return ok


def main():
    provider = sys.argv[1].lower() if len(sys.argv) > 1 else "azure"
    if provider not in REQUIRED_VARS and provider != "all":
        print("Usage: python3 check_env.py [azure|gemini|elevenlabs|all]")
        return 1
    return 0 if check_env(provider) else 1


if __name__ == "__main__":
    raise SystemExit(main())
