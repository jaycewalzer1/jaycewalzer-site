Fractal Shorts Lab treats short fractal zoom videos as an experiment, with views as the metric. Every video is rendered from a JSON spec that holds every knob: which set, where the zoom goes, how deep, how fast, palette, saturation, hue and the pitch of the synth audio. The renderer, written with Numba, ends each zoom on a mini copy of the set or a self-similar point, so the video loops.

Each posted video is logged with its title, hashtags and call to action. A feature pass measures the files themselves: how dark and how saturated the first second is, how much of the zoom is black, how cleanly the loop seam joins. Performance from YouTube Studio is appended as dated snapshots, and an analysis pass fits single features, a ridge regression and tree models, checks whether any of them beats guessing the average, and Thompson-samples the next batch. A person reads that and writes the next specs.

Of the first nine measured videos, one 9-second zoom reached 49,825 views and the next best about 11,000. The 9–10 second zooms were watched 125–147% through, against 76–117% for 14–27 seconds. No model clearly beats guessing the average yet.

stack: Python, Numba, NumPy, pandas, scikit-learn, matplotlib, ffmpeg
links: https://github.com/jaycewalzer1/fractal-shorts-lab
