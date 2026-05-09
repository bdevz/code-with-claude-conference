#!/usr/bin/env python3
"""
Download transcripts for all Code with Claude SF conference sessions.

Methods (tried in order):
1. youtube_transcript_api - fastest, uses YouTube's own captions
2. yt-dlp subtitle extraction - fallback for auto-generated subs
3. Whisper transcription - downloads audio and transcribes locally (use --whisper flag)

Usage:
    python download_transcripts.py              # Methods 1 & 2 only
    python download_transcripts.py --whisper     # Also try Whisper for failed videos
    python download_transcripts.py --whisper --model medium  # Whisper with specific model
"""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

# Conference sessions data
SESSIONS = [
    {
        "id": "01-opening-keynote",
        "title": "Opening Keynote",
        "speakers": "Boris Cherny, Ami Vora, Dianne Penn, Angela Jiang, Katelyn Lesse, Cat Wu",
        "video_id": "GMIWm5y90xA",
    },
    {
        "id": "02-whats-new-claude-code",
        "title": "What's New in Claude Code",
        "speakers": "Dickson Tsai",
        "video_id": "IMZa42k6L6M",
    },
    {
        "id": "03-memory-dreaming-self-learning-agents",
        "title": "Memory and Dreaming for Self-Learning Agents",
        "speakers": "Mahesh Murag",
        "video_id": "y5TmF_6o6xk",
    },
    {
        "id": "04-caching-harnesses-advisors-github",
        "title": "Caching, Harnesses, and Advisors: Building on Claude at GitHub Scale",
        "speakers": "Mario Rodriguez, Brad Abrams",
        "video_id": "E9gaQHrw_rg",
    },
    {
        "id": "05-expanding-toolkit",
        "title": "The Expanding Toolkit",
        "speakers": "Lucas Gonzalez",
        "video_id": "7xco5Qd2Oo8",
    },
    {
        "id": "06-production-faster-managed-agents",
        "title": "How to Get to Production Faster with Claude Managed Agents",
        "speakers": "Jess Yan, Lance Martin",
        "video_id": "DlTCu_pNDHE",
    },
    {
        "id": "07-conversation-dario-daniela-amodei",
        "title": "A Conversation with Dario Amodei & Daniela Amodei",
        "speakers": "Dario Amodei, Daniela Amodei, Ami Vora",
        "video_id": "OFDm3T7pVlc",
    },
    {
        "id": "08-live-coding-boris-jarred",
        "title": "Live Coding Session with Boris Cherny and Jarred Sumner",
        "speakers": "Boris Cherny, Jarred Sumner",
        "video_id": "bJKdXhnw7NU",
    },
    {
        "id": "09-managed-agents-asana-ai",
        "title": "Building with Claude Managed Agents and Asana AI Teammates",
        "speakers": "Arnab Bose",
        "video_id": "EdmuYPBt_EM",
    },
]

BASE_DIR = Path(__file__).parent.parent
TRANSCRIPT_DIR = BASE_DIR / "transcripts"
AUDIO_DIR = BASE_DIR / "audio"


def download_with_youtube_transcript_api(video_id: str) -> list[dict] | None:
    """Try downloading transcript using youtube_transcript_api."""
    try:
        from youtube_transcript_api import YouTubeTranscriptApi

        transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)

        transcript = None
        try:
            transcript = transcript_list.find_transcript(["en"])
        except Exception:
            try:
                transcript = transcript_list.find_generated_transcript(["en"])
            except Exception:
                for t in transcript_list:
                    try:
                        transcript = t.translate("en")
                    except Exception:
                        transcript = t
                    break

        if transcript is None:
            return None

        fetched = transcript.fetch()
        entries = []
        for entry in fetched:
            if hasattr(entry, "text"):
                entries.append({
                    "text": entry.text,
                    "start": getattr(entry, "start", 0),
                    "duration": getattr(entry, "duration", 0),
                })
            elif isinstance(entry, dict):
                entries.append(entry)
        return entries if entries else None
    except Exception as e:
        print(f"  [youtube_transcript_api] {e.args[0][:80] if e.args else e}")
        return None


def download_with_ytdlp_subs(video_id: str) -> list[dict] | None:
    """Try downloading subtitles using yt-dlp."""
    import tempfile

    with tempfile.TemporaryDirectory() as tmpdir:
        try:
            result = subprocess.run(
                [
                    "yt-dlp",
                    "--write-auto-sub",
                    "--sub-lang", "en",
                    "--skip-download",
                    "--sub-format", "json3",
                    "-o", f"{tmpdir}/%(id)s",
                    f"https://www.youtube.com/watch?v={video_id}",
                ],
                capture_output=True, text=True, timeout=60,
            )
            json3_path = Path(tmpdir) / f"{video_id}.en.json3"
            if json3_path.exists():
                with open(json3_path) as f:
                    data = json.load(f)
                entries = []
                for event in data.get("events", []):
                    if "segs" in event:
                        text = "".join(
                            seg.get("utf8", "") for seg in event["segs"]
                        ).strip()
                        if text:
                            entries.append({
                                "text": text,
                                "start": event.get("tStartMs", 0) / 1000,
                                "duration": event.get("dDurationMs", 0) / 1000,
                            })
                return entries if entries else None
        except Exception as e:
            print(f"  [yt-dlp subs] {e}")
    return None


def download_audio(video_id: str) -> Path | None:
    """Download audio using yt-dlp for Whisper transcription."""
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    audio_path = AUDIO_DIR / f"{video_id}.mp3"

    if audio_path.exists():
        print(f"  [audio] Using cached: {audio_path.name}")
        return audio_path

    try:
        result = subprocess.run(
            [
                "yt-dlp",
                "-x", "--audio-format", "mp3",
                "--audio-quality", "5",
                "-o", str(audio_path),
                f"https://www.youtube.com/watch?v={video_id}",
            ],
            capture_output=True, text=True, timeout=600,
        )
        if audio_path.exists():
            return audio_path
        # yt-dlp sometimes appends format extension
        for p in AUDIO_DIR.glob(f"{video_id}.*"):
            return p
    except Exception as e:
        print(f"  [audio download] {e}")
    return None


def transcribe_with_whisper(audio_path: Path, model_name: str = "base") -> list[dict] | None:
    """Transcribe audio file using OpenAI Whisper."""
    try:
        import whisper
        print(f"  [whisper] Loading model '{model_name}'...")
        model = whisper.load_model(model_name)
        print(f"  [whisper] Transcribing {audio_path.name}...")
        result = model.transcribe(str(audio_path), language="en")

        entries = []
        for segment in result.get("segments", []):
            entries.append({
                "text": segment["text"].strip(),
                "start": segment["start"],
                "duration": segment["end"] - segment["start"],
            })
        return entries if entries else None
    except Exception as e:
        print(f"  [whisper] {e}")
        return None


def format_timestamp(seconds: float) -> str:
    """Convert seconds to HH:MM:SS format."""
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    if h > 0:
        return f"{h}:{m:02d}:{s:02d}"
    return f"{m}:{s:02d}"


def save_transcript(session: dict, transcript_data: list[dict], method: str) -> None:
    """Save transcript in both JSON and readable text format."""
    session_id = session["id"]

    json_path = TRANSCRIPT_DIR / f"{session_id}.json"
    with open(json_path, "w") as f:
        json.dump({
            "session": session,
            "method": method,
            "transcript": transcript_data,
        }, f, indent=2)

    txt_path = TRANSCRIPT_DIR / f"{session_id}.txt"
    with open(txt_path, "w") as f:
        f.write(f"# {session['title']}\n")
        f.write(f"# Speakers: {session['speakers']}\n")
        f.write(f"# YouTube: https://www.youtube.com/watch?v={session['video_id']}\n")
        f.write(f"# Method: {method}\n")
        f.write(f"# {'=' * 60}\n\n")

        for entry in transcript_data:
            timestamp = format_timestamp(entry.get("start", 0))
            text = entry.get("text", "").strip()
            if text:
                f.write(f"[{timestamp}] {text}\n")

    print(f"  Saved: {json_path.name} + {txt_path.name} ({len(transcript_data)} segments)")


def main():
    parser = argparse.ArgumentParser(description="Download conference transcripts")
    parser.add_argument("--whisper", action="store_true",
                        help="Use Whisper for videos without captions (downloads audio)")
    parser.add_argument("--model", default="base",
                        help="Whisper model size: tiny, base, small, medium, large (default: base)")
    parser.add_argument("--sessions", nargs="*",
                        help="Only process specific session IDs (e.g., 01 02 03)")
    args = parser.parse_args()

    TRANSCRIPT_DIR.mkdir(parents=True, exist_ok=True)

    sessions = SESSIONS
    if args.sessions:
        sessions = [s for s in SESSIONS if any(sid in s["id"] for sid in args.sessions)]

    print(f"Downloading transcripts for {len(sessions)} sessions...")
    print(f"Output directory: {TRANSCRIPT_DIR}")
    if args.whisper:
        print(f"Whisper enabled (model: {args.model})")
    print()

    success_count = 0
    failed = []

    for session in sessions:
        session_id = session["id"]
        print(f"[{session_id}] {session['title']}")

        # Skip if already downloaded
        if (TRANSCRIPT_DIR / f"{session_id}.json").exists():
            print("  Already downloaded, skipping (delete .json to re-download)")
            success_count += 1
            print()
            continue

        # Method 1: youtube_transcript_api
        entries = download_with_youtube_transcript_api(session["video_id"])
        if entries:
            save_transcript(session, entries, "youtube_transcript_api")
            success_count += 1
            print()
            continue

        # Method 2: yt-dlp subtitles
        print("  Trying yt-dlp subtitle extraction...")
        entries = download_with_ytdlp_subs(session["video_id"])
        if entries:
            save_transcript(session, entries, "yt-dlp")
            success_count += 1
            print()
            continue

        # Method 3: Whisper (if enabled)
        if args.whisper:
            print("  Trying Whisper transcription...")
            audio_path = download_audio(session["video_id"])
            if audio_path:
                entries = transcribe_with_whisper(audio_path, args.model)
                if entries:
                    save_transcript(session, entries, f"whisper-{args.model}")
                    success_count += 1
                    print()
                    continue

        print("  FAILED: No transcript obtained")
        failed.append(session)
        print()

    print(f"\n{'=' * 60}")
    print(f"Results: {success_count}/{len(sessions)} transcripts downloaded")
    if failed:
        print(f"\nFailed sessions:")
        for s in failed:
            print(f"  - {s['title']} ({s['video_id']})")
        if not args.whisper:
            print(f"\nTip: Run with --whisper to try local audio transcription")
            print(f"     python {sys.argv[0]} --whisper --model medium")

    # Save session metadata
    meta_path = TRANSCRIPT_DIR / "sessions_metadata.json"
    with open(meta_path, "w") as f:
        json.dump(SESSIONS, f, indent=2)


if __name__ == "__main__":
    main()
