import os

ENTRY = """LOCKED LOOK: Milo, round face/teal bob/amber scarf/cream overalls/3-head body (original).
1 SHEET front/3-4/side/back+6 expressions+4 poses+hands+palette hex+outfit/prop. Anchors=face,hair,scarf,palette,proportions; paste verbatim always.
2 SHOT "[anchors][action/expression][wardrobe/prop][set]cam[lens/angle/move]light[key/time]2D cel clean-line; neg:extra fingers,outfit/hair change,morph face,text" 1 action/3-5s, approved stills=start/end.
3 LOCK seed family+ref image/LoRA .7-.9 every shot; fixed wardrobe/prop/set, eyeline, screen direction; last frame seeds next; drift=regenerate.
4 SOUND 1 voice (age/pitch/accent,140wpm) cloned once; dialogue timed .4s pauses before animating; phoneme lip-sync, check p/b/m; ambience -30dB, music -18dB under voice, SFX on action.
5 FINISH denoise/deflicker/fix hands-eyes/interpolate 24fps/upscale 2x last; 1920x1080 H.264, -14LUFS.
6 FIX drift>ref up,motion down; swap>anchors first; lips>shorter slower; flicker>denoise down,re-interpolate."""


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
