#!/usr/bin/env python3
"""Gemini text-to-speech for narration (voice Charon by default).

Usage: python3 tools/tts_gemini.py <script.md> <out.wav> [--model gemini-3.8-flash-tts] [--voice Charon] [--style "..."]
       (several pairs allowed: a.md a.wav b.md b.wav ...)

--style replaces the first paragraph of the block (the "Read this like..." line); the script's extra
per-part sentences ("In the countdown...", "Let the last four lines...") are kept and appended to it.

The prompt is the first ``` block under the script's "## Voice" heading (style line + text), what the owner
pastes into AI Studio. Sent as one plain text, the model reads the style line aloud (Part 3, 12 Dec 2026), so
by default it goes out as "### DIRECTOR'S NOTES" (the style line) + "#### TRANSCRIPT" (the text); --plain
sends the block as it is. Always check the take with speech-to-text before using it. The key is never stored in the repo: it is read from the file named in
GEMINI_KEY_FILE, or GEMINI_API_KEY, or left out when a network secret on the environment adds it.
"""
import base64, json, os, re, subprocess, sys, tempfile, time

API = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


BASE = "Read this like a calm, low, late-night storyteller. Slow pace, quiet suspense, never dramatic. " \
       "Leave a clear pause after every full stop. When you quote Meera, a ten-year-old girl, say her words " \
       "softer and a little slower."


def notes_prompt(block):
    """Style paragraph -> DIRECTOR'S NOTES, text -> TRANSCRIPT: a plain style line in front of the text gets read aloud."""
    head, _, text = block.partition("\n\n")
    return "### DIRECTOR'S NOTES\n" + head.strip() + "\n\n#### TRANSCRIPT\n" + text.strip()


def prompt_of(md_path, style=None, notes=True):
    md = open(md_path, encoding="utf-8").read()
    sec = md[md.find("## Voice"):] if "## Voice" in md else md
    m = re.search(r"```\n(.*?)\n```", sec, re.S)
    if not m: sys.exit(f"no ``` block under '## Voice' in {md_path}")
    block = m.group(1).strip()
    if style:
        head, _, text = block.partition("\n\n")
        extra = head[len(BASE):].strip() if head.startswith(BASE) else ""
        block = (style.strip() + (" " + extra if extra else "")) + "\n\n" + text.strip()
    return notes_prompt(block) if notes else block


def key_header(tmpdir):
    key = None
    if os.environ.get("GEMINI_KEY_FILE"): key = open(os.environ["GEMINI_KEY_FILE"]).read().strip()
    elif os.environ.get("GEMINI_API_KEY"): key = os.environ["GEMINI_API_KEY"].strip()
    if not key: return []
    hf = os.path.join(tmpdir, "h.txt")
    with open(os.open(hf, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w") as f: f.write(f"x-goog-api-key: {key}\n")
    return ["-H", f"@{hf}"]


def tts(prompt, out_wav, model, voice, tries=5):
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    with tempfile.TemporaryDirectory() as td:
        bf = os.path.join(td, "body.json"); json.dump(body, open(bf, "w"))
        for k in range(tries):
            r = subprocess.run(["curl", "-s", "--max-time", "300", "-X", "POST", API.format(model=model),
                                "-H", "Content-Type: application/json", *key_header(td), "-d", f"@{bf}"],
                               capture_output=True, text=True)
            try: d = json.loads(r.stdout)
            except Exception: d = {"error": {"code": 0, "message": (r.stdout or r.stderr)[:300]}}
            if "error" not in d:
                try:
                    part = d["candidates"][0]["content"]["parts"][0]["inlineData"]
                except (KeyError, IndexError):
                    print("  no audio in reply:", json.dumps(d)[:300]); time.sleep(5); continue
                mime = part.get("mimeType", ""); raw = base64.b64decode(part["data"])
                open(out_wav + ".raw", "wb").write(raw)            # keep the reply: a parse problem never costs another request
                print(f"  reply: {mime}, {len(raw)} bytes")
                m = re.search(r"rate=(\d+)", mime)
                if raw[:4] == b"RIFF" or "wav" in mime: src = ["-i", out_wav + ".raw"]
                elif "mpeg" in mime or "mp3" in mime or raw[:3] == b"ID3": src = ["-i", out_wav + ".raw"]
                else: src = ["-f", "s16le", "-ar", m.group(1) if m else "24000", "-ac", "1", "-i", out_wav + ".raw"]
                subprocess.run(["ffmpeg", "-v", "error", "-y", *src, out_wav], check=True)
                os.remove(out_wav + ".raw")
                return True
            e = d["error"]; print(f"  try {k + 1}: {e.get('code')} {e.get('status', '')} {e.get('message', '')[:160]}")
            if e.get("code") in (429, 500, 502, 503, 504, 0): time.sleep(min(60, 8 * (k + 1))); continue
            return False
    return False


def main():
    a = sys.argv[1:]; model, voice, style = "gemini-3.8-flash-tts", "Charon", None
    if "--style" in a: i = a.index("--style"); style = a[i + 1]; del a[i:i + 2]
    notes = "--plain" not in a; a = [x for x in a if x != "--plain"]
    if "--model" in a: i = a.index("--model"); model = a[i + 1]; del a[i:i + 2]
    if "--voice" in a: i = a.index("--voice"); voice = a[i + 1]; del a[i:i + 2]
    a = [x for x in a if x != "--dry"]
    if len(a) < 2 or len(a) % 2: sys.exit(__doc__)
    for md, wav in zip(a[::2], a[1::2]):
        if "--dry" in sys.argv: print(prompt_of(md, style, notes)); print("---"); continue
        ok = tts(prompt_of(md, style, notes), wav, model, voice)
        dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav],
                             capture_output=True, text=True).stdout.strip() if ok else "-"
        print(f"{'OK ' if ok else 'FAIL'} {md} -> {wav} ({dur} s, {model}, {voice})")


if __name__ == "__main__":
    main()
