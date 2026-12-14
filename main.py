import os

TEXT = """1 LOCK: Bramble, stout hedgehog baker, 4 heads tall, cream muzzle, chipped tooth, brass spectacles, sage apron, rust sweater, flour-dusted quills; #7A8B5A/#B5542D/#F2E4C9. Sheet: front/side/back+6 expressions. Paste anchor verbatim, never paraphrase.
2 PROMPT: [anchor]+[action]+[place,time]+[35mm push-in]+[warm window key, soft fill]+[gouache, brush grain]. Negative: extra limbs, outfit swap, text, watermark.
3 KEEP: one seed; sheet as reference 0.75; LoRA if supported; outfit/palette fixed; props as drawn; reuse background plates; end on held pose, next shot from that frame.
4 VOICE: cloned warm baritone 140wpm; record lines first, animate mouth to track; lip-sync after lock; ambience -26dB, music -14dB under speech, SFX on visible actions only.
5 POLISH: deflicker, face-restore, upscale 2x, 24fps; H.264 1080p 12Mbps, -14 LUFS.
IF drift: raise ref weight/re-roll. Outfit swap: repeat anchor, lower motion. Lips slip: re-time, redo mouth only."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        print(TEXT)


if __name__ == "__main__":
    main()
