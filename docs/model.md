# Method card

This project does not train an ML model. It optimizes one interpretable threshold for a robust statistical stack. Center is the temporal median; scale is max(1, 1.4826×median absolute deviation). Values within threshold×scale of center are retained, then averaged. This single-pass algorithm differs from iterative sigma clipping.

Four candidates (1.5, 2.5, 3.5, 5) are evaluated on complete impact scenes, seeds 100–107. Mean scene RMSE selects 5.0. Test seeds 300–315 never enter selection. No supervised labels, external training data, pretrained models or API calls are involved. The optimization target favors global RMSE, not moving-object preservation or unbiased source photometry.

Intended use is reproducible education about robust stacking. Non-goals include real telescope processing and scientific source-flux certification. With nine samples, scale estimates are uncertain. A genuine transient may be rejected; the moving-source experiment makes that failure visible. Negative noisy counts remain numeric observations; no implicit clipping changes the science metrics.
