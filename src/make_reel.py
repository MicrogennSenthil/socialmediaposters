#!/usr/bin/env python3
"""Make a vertical reel with voiceover + captions from the 3 scene PNGs.
Usage: make_reel.py <Name> <scenes_dir> <out_dir>
Needs: ffmpeg, edge-tts (both exist inside the moneyprinterturbo-api container)."""
import subprocess, sys, os, json
name, scenes, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
VOICE = "en-IN-NeerjaNeural"
NARR = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "narration.json")))
lines = NARR.get(name) or NARR["default"]
parts = []
for i, kind in enumerate(["hook", "solve", "cta"]):
    txt = lines[i]
    mp3 = f"{out}/{name}_{kind}.mp3"; srt = f"{out}/{name}_{kind}.srt"
    subprocess.run(["edge-tts", "--voice", VOICE, "--text", txt, "--write-media", mp3, "--write-subtitles", srt], check=True)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3]).decode()) + 0.4
    png = f"{scenes}/reel_{name}_{kind}.png"
    seg = f"{out}/{name}_{kind}.mp4"
    vf = "scale=1080:1920,format=yuv420p"
    cmd = ["ffmpeg", "-y", "-loop", "1", "-t", f"{dur:.2f}", "-i", png, "-i", mp3, "-vf", vf,
           "-af", "apad", "-shortest", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-c:a", "aac", "-ar", "44100", "-ac", "2", seg]
    subprocess.run(cmd, check=True)
    parts.append(seg)
lst = f"{out}/{name}_list.txt"
open(lst, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
final = f"{out}/reel_{name}.mp4"
subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", final], check=True)
print("DONE", final)
