# Explain StarStack

Taking several pictures can reduce random noise. But a bright detector artifact can spoil a simple average. A robust method ignores unusual readings—useful until the unusual reading is a real object moving across the picture.

## Ten reviewer questions

1. What data are real? The computed results are real executions; every image and sensor effect is simulated.
2. Why compare three methods? Mean preserves ordinary averages; median resists extremes; clipped mean balances both.
3. What is MAD? The median distance from the median value, a robust spread estimate.
4. Why a scale floor? Identical samples otherwise produce zero scale; the one-count floor is an explicit design choice.
5. How is the threshold chosen? Validation-only RMSE across four candidate values.
6. Is this trained AI? No; it is statistical optimization, with no unnecessary neural model.
7. Can truth leak into stacking? The function receives only observed exposures and its settings.
8. Why does a moving star lose flux? Its brief bright appearance at one pixel can be rejected as an outlier.
9. Does better RMSE guarantee accurate astronomy? No; global error can hide source-specific bias.
10. What would improve realism? Real calibrated exposures, registration, detector models, source photometry and independent field evaluation.
