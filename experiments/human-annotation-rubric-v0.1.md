# Human Visual Annotation Rubric v0.1

**Status:** Proposed pilot rubric; not yet expert-validated  
**Applies to:** Met Chinese landscape reference set v0.1  
**No ratings have been assigned by this document.**

## Purpose and limits

This rubric makes selected visual judgments explicit and reviewable. It is not a universal ranking of artistic merit, a historical-authenticity test, or a substitute for domain-expert review. Ratings are ordinal, dimension-specific, and supported by written evidence. Do not collapse them into one aesthetic score.

The machine-readable version is knowledge/annotation-rubric-v0.1.json. Annotation records may include an optional ratings array under each human annotation, using these dimension IDs and scale.

## General 1–5 scale

| Score | Anchor |
|---:|---|
| 1 | Very weak or unclear evidence; organization is difficult to discern or substantially inconsistent. |
| 2 | Limited evidence; relevant features are present but weakly developed or poorly integrated. |
| 3 | Moderate evidence; recognizable, with notable strengths and weaknesses. |
| 4 | Strong evidence; coherent and effectively integrated across much of the work. |
| 5 | Exceptionally strong evidence; highly coherent, purposeful, and sustained throughout. |

If a dimension cannot be assessed, omit the rating and explain why. Do not use a fabricated midpoint or zero.

## Dimensions

### 1. Composition coherence — composition_coherence
Assess organization of major visual masses, focal emphasis, balance, and movement across the image.

- 1: Major masses or focal relationships are difficult to identify; arrangement is substantially fragmented.
- 2: Some organization is visible, but balance or hierarchy is weak or inconsistent.
- 3: A readable arrangement exists, though emphasis or balance is uneven.
- 4: Major masses and focal hierarchy are clearly organized and generally balanced.
- 5: A highly coherent, purposeful arrangement sustains visual movement and balance across the whole work.

### 2. Spatial legibility — spatial_legibility
Assess overlap, scale, placement, atmospheric cues, and foreground/middle-ground/background organization. Do not assume a single-point perspective system.

- 1: Spatial relationships are largely indeterminate or contradictory.
- 2: A few depth cues appear, but spatial organization remains difficult to follow.
- 3: Some planes or depth relationships are readable, with ambiguity or inconsistency.
- 4: Multiple spatial cues work together to make the scene legible while preserving intended ambiguity.
- 5: Spatial relationships are exceptionally clear and integrated, without requiring Western linear perspective.

### 3. Brush-mark articulation — brush_mark_articulation
Assess observable variation, direction, rhythm, and integration of contours and brush marks with depicted forms. This is not a judgment of period authenticity or school membership.

- 1: Marks provide little readable structural or textural information, or are substantially incoherent.
- 2: Some useful marks occur, but their direction or integration is inconsistent.
- 3: Marks communicate some forms or textures, with mixed control or integration.
- 4: Marks are generally purposeful and reinforce form, texture, or movement.
- 5: Marks are highly differentiated and integrated, sustaining form, texture, and movement throughout.

### 4. Tonal and wash organization — tonal_wash_organization
Assess ink density, tonal range, wash transitions, and value relationships. Consider image reproduction quality before judging subtle tones.

- 1: Tonal relationships are difficult to distinguish or appear largely uncontrolled.
- 2: A limited tonal structure is visible, but transitions or value relationships are weak.
- 3: A readable tonal range exists, with uneven transitions or local inconsistencies.
- 4: Tonal contrasts and washes are coherent and support form and atmosphere.
- 5: Tonal and wash relationships are exceptionally integrated and nuanced across the work.

### 5. Negative-space integration — negative_space_integration
Assess how open areas, mist, blank regions, and pauses interact with depicted forms and overall composition.

- 1: Open areas appear disconnected or undermine the readability of the composition.
- 2: Some open areas contribute, but their relationship to forms is inconsistent.
- 3: Negative space is partly integrated, though some areas feel unresolved or uneven.
- 4: Open areas and depicted forms generally reinforce one another.
- 5: Negative space is exceptionally purposeful and integral to spatial and compositional organization.

## Review protocol

1. Use anonymized reference IDs. Do not show artist, period, title, or curatorial notes during initial scoring. Visible inscriptions in the artwork cannot be blinded; do not transcribe them unless required by the task.
2. Obtain at least two independent reviews. Reviewers submit ratings and rationale before discussion.
3. Keep each reviewer record unchanged. Store adjudication separately with its rationale.
4. Use normalized [x, y, width, height] regions against the full downloaded image. State whether a region refers to artwork surface, mounting, inscription, seal, or another visible area.
5. Report per-dimension score distributions, missingness, raw agreement, and an appropriate ordinal inter-rater statistic (e.g., weighted Cohen's kappa for two raters or Krippendorff's alpha for multiple raters).
6. Do not assign evaluation splits until the sampling protocol is approved. Keep any eventual test references and annotations held out from notation design and tuning.

## Annotation record extension

Each human annotation may include:

```json
{
  "ratings": [
    {
      "dimension": "composition_coherence",
      "score": 4,
      "rationale": "Identify visible evidence supporting the ordinal judgment."
    }
  ]
}
```

The ratings array is optional. Omit dimensions that cannot be assessed and explain missingness in the annotation rationale. The schema and runtime validator constrain dimension IDs and integer scores from 1 to 5.

## Pilot readiness checklist

- [ ] Two reviewers with relevant visual-analysis competence identified.
- [ ] Review instructions and anonymized image IDs prepared.
- [ ] Independent pilot ratings completed.
- [ ] Disagreement reviewed; rubric revised only with a version increment.
- [ ] Inter-rater agreement and missingness reported.
- [ ] Held-out split designed before any system tuning.
