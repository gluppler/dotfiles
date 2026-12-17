import json
from pathlib import Path
import re
import subprocess
import unittest


ROOT = Path(__file__).resolve().parents[2]


def run_scene(width, height, random, events, *, private=False, reveal=True):
    source = (ROOT / "modules/system/kh-boot.nix").read_text()
    script = source.split('cat > "$dir/kingdom-hearts.script" <<\'EOF\'\n')[1].split("\n    EOF")[0]
    script = re.sub(
        r"\$\{toString \((\d+) \+ builtins.length privatePlates\)\}",
        lambda match: str(int(match[1]) + (2 if private else 0)),
        script,
    )
    script = script.replace('${if config.workstation.khBoot.enableIllustrationReveal then "1" else "0"}', str(int(reveal)))
    script = script.replace("${khPalette.fontData}", "KHData")
    script = re.sub(r"\bfun\b", "function", script)
    script = re.sub(r"(function(?: \w+)?\([^)]*\) \{)", r"\1 const local = {};", script)
    driver = """
const [w,h,random,events]=JSON.parse(process.argv[1]);
const state={}, callbacks={}, sprites=[], reads=[];
const Window={GetWidth:()=>w, GetHeight:()=>h, SetBackgroundTopColor(){}, SetBackgroundBottomColor(){}};
Object.assign(Math, {Max:Math.max, Min:Math.min, Int:Math.floor, Random:()=>random,
                     Clamp:(n,a,b)=>Math.min(Math.max(n,a),b)});
const Plymouth=new Proxy({}, {get:(_,key)=>(cb)=>callbacks[key]=cb});
function bitmap(name,w,h) {
    return {name,w,h,GetWidth:()=>w,GetHeight:()=>h,Scale:(x,y)=>bitmap(name,x,y)};
}
function Image(name) {
    reads.push(name);
    const sizes={'emblem.png':[960,540], 'wayfinder.png':[96,96], 'fill.png':[256,1],
                 'plate-0.png':[651,840], 'plate-1.png':[650,824],
                 'detail-0.png':[440,380], 'detail-1.png':[404,355],
                 'plate-2.png':[500,500], 'plate-3.png':[500,500],
                 'detail-2.png':[352,358], 'detail-3.png':[347,340],
                 'plate-4.png':[650,866], 'plate-5.png':[267,311],
                 'detail-4.png':[470,415], 'detail-5.png':[201,187]};
    return bitmap(name,...(sizes[name] || [1,1]));
}
Image.Text=(text,r,g,b,a,font)=>bitmap(text,text.length*parseInt(font.split(' ')[1]),20);
function Sprite(image) {
    const item={image,opacity:1, SetImage(i){this.image=i}, SetPosition(x,y,z){Object.assign(this,{x,y,z})},
                SetOpacity(o){this.opacity=o}};
    sprites.push(item);
    return item;
}
"""
    after = """
for (const [kind,...args] of events) callbacks['Set'+kind+'Function'](...args);
process.stdout.write(JSON.stringify({sprites,reads,callbacks:Object.keys(callbacks)}));
"""
    return json.loads(subprocess.check_output(
        ["node", "-e", driver + script + after, json.dumps([width, height, random, events])],
        text=True,
    ))


class PlymouthGalleryTests(unittest.TestCase):
    def test_wayfinder_tracks_real_progress_without_covering_prompts(self):
        for w, h in ((640, 480), (1366, 768), (1920, 1080), (2560, 1440), (3440, 1440)):
            for progress in (-0.1, 0, 0.27, 0.80, 1, 1.1):
                with self.subTest(display=(w, h), progress=progress):
                    events = [["BootProgress", 1, 0.4], ["BootProgress", 2, progress]]
                    sprites = run_scene(w, h, 0, events)["sprites"]
                    items = {s["image"]["name"]: s for s in sprites if s.get("image")}
                    rail, fill = items["rail.png"], items["fill.png"]
                    self.assertIn("wayfinder.png", items)
                    marker = items["wayfinder.png"]
                    center = marker["x"] + marker["image"]["w"] / 2
                    expected = int(rail["image"]["w"] * min(1, max(0, progress)))
                    self.assertAlmostEqual(center, rail["x"] + expected, delta=1)
                    self.assertEqual(fill["image"]["w"] if fill["opacity"] else 0, expected)
                    self.assertGreaterEqual(marker["x"], 0)
                    self.assertLessEqual(marker["y"] + marker["image"]["h"], h)
                    self.assertNotIn("ESC  DIAGNOSTICS", items)

    def test_fast_boot_and_long_boot(self):
        for private, count in ((False, 4), (True, 6)):
            for first in range(count):
                with self.subTest(private=private, first=first):
                    progress = lambda t: ["BootProgress", t, t / 100]
                    events = [progress(t) for t in (0, 1, 2, 11)]
                    events.extend(progress(12 * step) for step in range(1, count + 1))
                    random = 1 if first == count - 1 else (first + .5) / count
                    scene = run_scene(2560, 1440, random, events, private=private)
                    plates = [name for name in scene["reads"] if name.startswith("plate-")]
                    expected = [f"plate-{(first + step) % count}.png" for step in range(count + 1)]
                    self.assertEqual(plates, expected)
                    self.assertEqual(scene["reads"][0], f"detail-{first}.png")
                    self.assertNotIn("SetRefreshFunction", scene["callbacks"])
                    self.assertNotIn("SetKeyboardInputFunction", scene["callbacks"])
                    self.assertNotIn("SetValidateInputFunction", scene["callbacks"])

    def test_illustrations_fit_without_stretching(self):
        for w, h in ((640, 480), (853, 480), (1024, 768), (2560, 1440), (3440, 1440), (3840, 2160)):
            for index, (iw, ih) in enumerate(((651, 840), (650, 824), (500, 500), (500, 500), (650, 866), (267, 311))):
                with self.subTest(screen=(w, h), index=index):
                    scene = run_scene(w, h, (index + .5) / 6, [], private=True, reveal=False)
                    art, logo = scene["sprites"][:2]
                    self.assertGreaterEqual(art["x"], logo["x"] + logo["image"]["w"] - w * .08)
                    self.assertGreaterEqual(art["y"], 0)
                    self.assertLessEqual(art["y"] + art["image"]["h"], h)
                    aw, ah = art["image"]["w"], art["image"]["h"]
                    self.assertLessEqual(abs(aw / iw - ah / ih), max(1 / iw, 1 / ih))
                    self.assertLessEqual(aw * ah * 4, 1536 * 1440 * 4)

    def test_early_handoff_and_disabled_reveal(self):
        early = run_scene(1280, 720, .7, [["BootProgress", 0.2, 1]])
        self.assertEqual(early["sprites"][0]["image"]["name"], "plate-2.png")
        off = run_scene(1280, 720, .7, [["BootProgress", 15, 0.5], ["BootProgress", 36, .9]], reveal=False)
        self.assertEqual(off["reads"][0], "plate-2.png")
        self.assertEqual(off["sprites"][0]["image"]["name"], "plate-2.png")
        self.assertFalse(any(name.startswith("detail-") for name in off["reads"]))

    def test_prompts_mask_password_and_freeze_gallery(self):
        for kind, answer, visible in (("Password", 3, "***_"), ("Question", "yes", "yes_")):
            with self.subTest(kind=kind):
                events = [["Display" + kind, "Unlock disk", answer], ["BootProgress", 12, .5]]
                scene = run_scene(1024, 768, 0, events)
                self.assertEqual(scene["sprites"][0]["opacity"], 0)
                for s in scene["sprites"]:
                    if s.get("image", {}).get("name") in ("rail.png", "fill.png", "wayfinder.png"):
                        self.assertEqual(s["opacity"], 0)
                self.assertEqual([s["image"]["name"] for s in scene["sprites"][-2:]], ["Unlock disk", visible])
                self.assertNotIn("plate-1.png", scene["reads"])
                normal = run_scene(1024, 768, 0, events + [["DisplayNormal"], ["BootProgress", 13, .6]])
                self.assertEqual(normal["sprites"][0]["opacity"], 1)
                self.assertIn("plate-1.png", normal["reads"])
                self.assertEqual([s["opacity"] for s in normal["sprites"][-2:]], [0, 0])


if __name__ == "__main__":
    unittest.main()
