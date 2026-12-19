# Evaluation protocol

Eight validation scenes and 64 test scenes are separated by complete seed sets. The four test families are clean, impacts, increased read noise and a moving source plus impacts. Each family has sixteen scenes; each scene has three paired method results. Full output contains 192 rows.

RMSE and signed mean error use all 1024 pixels. Integrated flux error is 100×sum(estimate−target)/sum(target−10), with known synthetic background 10. It measures whole-image flux, not an individual star aperture. Rejected fraction counts discarded pixel/exposure observations divided by 9216. Rejection fraction is not detection precision: real source variations and noise can also be rejected.

The figure includes family mean RMSE, every clipped flux error, a predetermined moving-source row-16 cross-section, and rejection-versus-RMSE scatter. Seed 300 is used for all demo scenes, not selected after seeing the largest error. No statistical significance claims are made. Within a fixed environment, generated artifacts reproduce exactly; other math libraries may differ in final floating-point bits.

Tests cover independent mean/median oracles, constant preservation, explicit outlier rejection, nonmutation, invalid pixels/thresholds/seeds, scoring arithmetic, seed determinism, split isolation, selected-threshold correctness, saved replay recomputation and HTTP route boundaries. Browser tests exercise scene/method changes, exposure scrubbing, exact exported values, pixel coordinates and mobile overflow. Scientific display images use a shared documented square-root stretch; numerical results are never taken from display pixels.
