"""Fractal Shorts Lab: a loop that picks the next video.

Real material: frames of spec z101 rendered by the repo's own render/zoom.py on 2026-11-30
(HQ=0; seahorse valley, 40.1 doublings, 1.17 trillion x in 9 s, 42 keyframes, loop_type mini_match),
the spec file itself, and the repo's charts as of commit 334eede (views_leaderboard.png,
model_compare.png). Media lives in explainers/media/fractal-shorts/.
Style: footage first. Real zoom frames pushed into, the actual spec on screen, a cycle diagram
for the loop, then the repo's own charts panned slowly. Few words.
"""
import json

from style import *

M = os.path.join(HERE, "media", "fractal-shorts")


def img(name, h):
    im = ImageMobject(os.path.join(M, name))
    im.height = h
    return im


class FractalShorts(Explainer):
    title = "Fractal Shorts Lab"
    subtitle = "zoom videos, run as an experiment"

    def construct(self):
        self.title_card()
        meta = json.load(open(os.path.join(M, "z101.json")))

        # 1. the real zoom, frame by frame, as a filmstrip that pushes in
        times = [0, 2, 4, 6, 8]
        strip = Group(*[img(f"f{t}.jpg", 4.6) for t in times]).arrange(RIGHT, buff=0.25).move_to(UP * 0.45)
        labels = VGroup(*[T(f"{t} s", 26, MUTED).next_to(f, UP, buff=0.12) for t, f in zip(times, strip)])
        cap = self.say(None, "One Short: nine seconds into the Mandelbrot set.", wait=0.2)
        self.play(LaggedStart(*[FadeIn(f, shift=LEFT * 0.2) for f in strip], lag_ratio=0.25), FadeIn(labels), run_time=3)
        self.wait(1.2)
        zf = meta["zoom_factor"]
        zs = f"{zf / 1e12:.2f} trillion x" if zf >= 1e12 else f"{zf / 1e9:.2f} billion x"
        zoom = T(f"{zs}  ·  {meta['depth_doublings_actual']} doublings", 32, GOLD)
        zoom.next_to(strip, DOWN, buff=0.3)
        cap = self.say(cap, f"The view halves {round(meta['depth_doublings_actual'])} times in nine seconds.", wait=0.2)
        self.play(FadeIn(zoom), run_time=1)
        self.wait(1.8)
        self.play(FadeOut(Group(strip, labels, zoom)), FadeOut(cap), run_time=0.8)

        # 2. the spec that made it
        keys = ["set", "region", "depth_doublings", "duration_s", "palette", "saturation", "hue_shift", "pitch_semitones", "audio"]
        lines = VGroup(*[T(f'"{k}": {json.dumps(meta[k])}', 28, SEA if k in ("depth_doublings", "duration_s", "palette") else INK)
                         for k in keys]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        box = SurroundingRectangle(lines, color=MUTED, buff=0.3, stroke_width=1.5)
        name = I("specs/z101.json", 28, MUTED).next_to(box, UP, buff=0.15).align_to(box, LEFT)
        spec = VGroup(box, lines, name).move_to(LEFT * 3.2 + UP * 0.3)
        first = img("f0.jpg", 5.2).move_to(RIGHT * 3.6 + UP * 0.3)
        cap = self.say(None, "Every video comes from a spec that holds every knob.", wait=0.2)
        self.play(FadeIn(box), FadeIn(name), LaggedStart(*[FadeIn(l, shift=RIGHT * 0.1) for l in lines], lag_ratio=0.08), run_time=2.2)
        self.play(FadeIn(first, shift=LEFT * 0.2), run_time=1)
        self.wait(1.6)

        # 3. the loop seam: last frame lands on a mini copy of the first
        last = img("flast.jpg", 5.2).move_to(first)
        fl = T("first frame", 26, MUTED).next_to(first, DOWN, buff=0.15)
        cap = self.say(cap, "It ends on a tiny copy of the set, so the video loops.", wait=0.2)
        self.play(FadeOut(spec), first.animate.move_to(LEFT * 2.6 + UP * 0.3), FadeIn(fl), run_time=1.2)
        fl.add_updater(lambda m: m.next_to(first, DOWN, buff=0.15))
        last.move_to(RIGHT * 2.6 + UP * 0.3)
        ll = T("last frame", 26, MUTED).next_to(last, DOWN, buff=0.15)
        arrow = Arrow(first.get_right(), last.get_left(), color=GOLD, buff=0.25, stroke_width=3)
        self.play(FadeIn(last), FadeIn(ll), GrowArrow(arrow), run_time=1.4)
        self.wait(2.4)
        fl.clear_updaters()
        self.play(FadeOut(Group(first, last, fl, ll, arrow)), FadeOut(cap), run_time=0.8)

        # 4. the experiment loop
        steps = ["spec", "render", "post", "measure", "model", "decide"]
        R = 2.4
        nodes = VGroup()
        for i, s in enumerate(steps):
            a = PI / 2 - i * TAU / len(steps)
            c = Circle(radius=0.7, color=SEA if s != "model" else GOLD, stroke_width=2.5,
                       fill_color=BG, fill_opacity=1).move_to([R * 1.5 * np.cos(a), R * np.sin(a) + 0.35, 0])
            nodes.add(VGroup(c, T(s, 26, INK).move_to(c)))
        arcs = VGroup(*[Arrow(nodes[i][0].get_center(), nodes[(i + 1) % 6][0].get_center(), buff=0.76,
                              color=MUTED, stroke_width=2.5, max_tip_length_to_length_ratio=0.12) for i in range(6)])
        cap = self.say(None, "Post it, pull the numbers back, and let them pick the next batch.", wait=0.2)
        self.play(LaggedStart(*[FadeIn(n, scale=0.9) for n in nodes], lag_ratio=0.15), run_time=2.2)
        self.play(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.15), run_time=2.4)
        self.wait(1.2)
        cap = self.say(cap, "Titles, hashtags, colours and seam quality are all logged as features.", wait=1.6)
        self.play(FadeOut(VGroup(nodes, arcs)), FadeOut(cap), run_time=0.8)

        # 5. the repo's own charts
        lb = img("views_leaderboard.png", 5.4).move_to(UP * 0.55)
        frame = SurroundingRectangle(lb, color=MUTED, buff=0.08, stroke_width=1)
        cap = self.say(None, "Nine measured videos. One hit carries the board.", wait=0.2)
        self.play(FadeIn(lb), FadeIn(frame), run_time=1.2)
        self.play(Group(lb, frame).animate.scale(1.06).shift(RIGHT * 0.4 + UP * 0.1), run_time=4, rate_func=linear)
        self.play(FadeOut(Group(lb, frame)), run_time=0.8)

        mc = img("model_compare.png", 4.4).move_to(UP * 0.4)
        frame = SurroundingRectangle(mc, color=MUTED, buff=0.08, stroke_width=1)
        cap = self.say(cap, "Each model predicts a video it hasn't seen.", wait=0.2)
        self.play(FadeIn(mc), FadeIn(frame), run_time=1.2)
        self.play(Group(mc, frame).animate.scale(1.1), run_time=3, rate_func=linear)
        cap = self.say(cap, "None clearly beats guessing the average yet. The repo says so.", color=GOLD, wait=2.4)

        self.closing("Render, post, measure, decide.", "github.com/jaycewalzer1/fractal-shorts-lab")
