#!/usr/bin/env python3
"""Lock the Character, Lock the Look — reusable AI video formula (<=1000 chars)."""
import os

ENTRY = """Noa,9: round face,amber eyes,black bob+red clip,teal hoodie,mustard shorts,white sneakers,4-head;#0F766E/#F59E0B/#111827.
1 REF front/3-4/profile/back+6 expressions,neutral bg,same scale/outfit;keep face/body/full refs. LoRA if supported(15,NOA9,w.7)else image-ref.75;seed4217.
2 SHOT'NOA9[action/emotion],[set],[WS/MS/CU]35mm eye-level,key L+rim,flat2D,palette above.'Neg'new face/hair/outfit,extra fingers,text,watermark,morph,flicker.'Brackets only;1 action,3-5s,held ends.
3 LOCK seed/refs/wardrobe/props/bg hex+layout(bible,log ver). Outfit change on-screen/cut+caption;match eyeline/dir;bridge cutaway/6f morph.
4 VOICE one clone/TTS'bright,slight lisp'pitch+2 rate.95,fixed EQ/reverb. Dialogue first<=12char/s,.3s gaps;viseme sync p/b/m. Ambience-28,music-18dB ducked,SFX on action.
5 QC reject drift/warp/lip>80ms:seed+1,ref up,inpaint,deflicker;interpolate pans only. Upscale2x,1080x1920 H.264 CRF18 AAC48k,captions.
FIX drift:ref up;stiff:blink/breath;flicker:motion down;sync:retime audio."""

assert len(ENTRY) <= 1000, len(ENTRY)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
