# Problem Statement

**StarStack asks when rejecting unusual pixel values improves an astronomical image—and when it removes real changing signal.** Given nine synthetic exposures, compare mean, median, and robust clipped-mean stacks against the mean noiseless scene. Success means lower image RMSE without hiding integrated flux bias. Static stars are already aligned; moving objects are deliberately not tracked.

No telescope images, hardware or real observations are used. Pixel counts and detector impacts are synthetic. This is a statistical image-processing experiment, not a validated astronomical reduction pipeline.

![Interactive exposure comparison](docs/images/desktop.png)

## Run locally

Python 3.11+ is enough for simulation, optimization, tests and the demo server. No Python dependencies are required for the core application. From the repository root:

```sh
git clone https://github.com/mirmoosa1014-rgb/starstack.git
cd starstack
python3 -m unittest discover -s tests -v
python3 -m starstack.server
```

Open **http://127.0.0.1:8771**. Stop with Ctrl+C. Free port 8771 if another local process occupies it. The read-only server binds to loopback and serves an explicit route allowlist; it is not intended for public deployment. The demo loads committed results immediately, with no account, API, payment, or training step.

Choose a scene and stacking method, scrub the nine exposures, then enter pixel coordinates to inspect the measurements behind a result. The inspector uses black dots for observations, a red line for the selected estimate and a dashed black line for the clean reference. JSON export includes exact observations, all three results and the frozen threshold. The demo uses predetermined test seed 300 for every condition; it does not generate arbitrary new scenes in the browser.

## Reproduce

```sh
python3 -m starstack.experiment --quick
python3 -m starstack.experiment
# Optional publication figures
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-figures.txt
.venv/bin/python scripts/figures.py
# Optional real-browser checks; start the local server first
npm ci
npx playwright install chromium
npm test
```

Quick mode uses two validation seeds and two test seeds per family, writing to ignored `results/quick/`. Full mode uses eight validation scenes and 64 held-out test scenes, producing 192 method/scene rows. The bounded experiment runs locally in seconds. Plot/browser dependencies require a one-time download; subsequent core experiments work offline. Node 20+ is needed only for browser checks.

## Measured findings

Mean per-scene RMSE over sixteen test seeds, in synthetic counts:

| Condition | Mean | Median | Clipped mean |
|---|---:|---:|---:|
| Clean | 1.554 | 1.903 | 1.585 |
| Impacts | 12.564 | 1.955 | 1.603 |
| Higher read noise | 12.831 | 3.666 | 3.006 |
| Moving source + impacts | 12.565 | 2.441 | 2.220 |

Validation selected a threshold of **5 robust-scale units** from {1.5, 2.5, 3.5, 5}. Clipping slightly worsens clean-scene RMSE compared with the mean. It suppresses bright synthetic impacts, but moving-scene integrated flux error averages **−9.26%**, versus −6.83% for the median. Mean stacking retains huge positive impact contamination. No method is universally best, and low global RMSE does not prove preservation of a moving source.

![Held-out error, flux bias and moving-source cross-section](docs/images/evaluation.png)

## Methods and evaluation

Each 32×32 scene contains six Gaussian star profiles, constant background 10 counts, and nine exposures. Noise is Gaussian with variance equal to the noiseless count plus read-noise variance (9 nominal, 64 in the noisy family). This is a simplified approximation, **not a Poisson detector simulation**. Impact probability is 1.2% per pixel/exposure outside the clean family, adding 100–500 counts. The moving family adds a narrow source moving 2.5 pixels per exposure along row 16.

The mean and median operate independently at each pixel. Clipping uses temporal median center and `max(1 count, 1.4826 × MAD)` scale, rejects deviations beyond the selected threshold, then averages the retained values. It is a **single pass**, not iterative sigma clipping. The one-count floor prevents zero-MAD degeneracy. No truth or impact masks enter this estimator.

Validation uses impact scenes with seeds 100–107; test seeds 300–315 are frozen across four families. Threshold selection minimizes validation image RMSE. All methods receive identical exposures within each test scene. `benchmark.json` records candidates, selection, split seeds, full rows and summaries; `metrics.csv` is the flat export. `replays.json` stores seed 300, chosen in advance, for each family.

There is no trained neural or supervised ML model. A transparent robust estimator and four-way validation search are sufficient for this scoped question; adding a learned model without a defensible need would obscure the comparison. See [model/method card](docs/model.md).

## Limits

There is no registration, real point-spread-function calibration, Bayer processing, flat/dark correction, saturation, correlated detector noise, tracking, atmospheric turbulence, or physical radiation model. The reference is the temporal mean of clean exposures, including a moving-source trail; it is not a motion-corrected image. Flux is the sum above the known constant background across the entire image, not aperture photometry of an individual star. Display stretch clips values for viewing only; metrics use original unclipped counts. The benchmark does not establish scientific suitability for real telescope data.

See [architecture](docs/architecture.md), [evaluation](docs/evaluation.md), [plain-language explanation](docs/explain.md), [90-second demo](docs/demo.md), and [project summary](docs/project-summary.md).

## Sources and credits

The [Astropy sigma-clipping documentation](https://docs.astropy.org/en/stable/api/astropy.stats.sigma_clip.html) describes center/scale-based rejection and iterative clipping. StarStack implements its own deliberately simpler single-pass median/MAD estimator; it does not call Astropy or claim numerical equivalence. The visual reference is **Editorial Swiss** from [TheRollerBlader/motion-graphic-style-library](https://github.com/TheRollerBlader/motion-graphic-style-library).

The owner supplied portfolio goals and authorized project selection/publication. Codex selected and implemented this scoped simulator, evaluation, tests, interface and documentation. Review and understand the work before presenting it as personal engineering experience. No external dataset or pretrained assets are used. MIT license; see [LICENSE](LICENSE).
