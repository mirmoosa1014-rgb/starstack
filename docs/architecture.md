# Architecture

`starstack/core.py` defines seeded scene generation, three stacking methods, and scoring. `experiment.py` selects a threshold using separate validation scenes, then freezes it for testing. JSON/CSV artifacts feed the figure generator and read-only local UI. The browser never alters estimator outputs; it changes which measured result is displayed.

The estimator accepts only exposures, method and threshold. Hidden clean images and impact masks are passed only to scoring and explanatory displays. Each method uses identical observed exposures. No global random state is modified; scene generation uses a local seeded generator.

The server binds 127.0.0.1:8771 and serves explicit paths only. No POST, uploads, shell execution or external requests are supported. Native labels, keyboard controls, live status text, visible focus, numerical tables and mobile reflow support inspection. Images have accessible labels; the pixel inspector gives exact values beyond the raster display.

Scoring requires matching nonempty images containing finite numeric pixels (booleans are rejected). Percentage flux error is undefined when the reference has zero total above-background flux; `measure` raises `ValueError` for that case instead of dividing by zero. Negative nonzero reference flux retains the signed percentage definition.
