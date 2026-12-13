# PSR 0.2 Structural Analysis of the First Misty Landscape

**Status:** Automated notation-derived analysis; hosted CI pending  
**Date:** 2026-12-13

Run:

```bash
painting-psr-v0-2 analyze examples/first-misty-landscape-v0.2.psr.json --output build/first-misty-landscape-analysis.json
```

The report includes operation/role/primitive counts, coordinate bounds by role, operation ordering, brush centerline length, pressure mean and standard deviation, and explicitly uncalibrated ink/filled-area proxies.

The values derive from the score, not rendered pixels or a reference painting. The ink proxy sums segment length × base width × mean endpoint pressure × opacity; it is not a physical ink deposition model. Polygon area is summed without overlap correction. Role bounds do not imply depth or perspective. This is not an aesthetic score.
