from pathlib import Path

ENTRY = "H0-2 alarm+delta; line 'Changed while slept - what did AI do?'; loop=failure. C word Inter Bold lower; yellow numbers/times/danger. R 0-2 hook,2-6 rehook times,6-14 02/03:30/05,14-20 fail,20-27 balance,27-30 tomorrow? loop. Runway Gen3; ElevenLabs .9; CapCut 60fps. Reuse locks."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
