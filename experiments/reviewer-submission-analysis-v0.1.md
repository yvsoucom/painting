# Reviewer Submission Validation and Agreement Analysis v0.1

**Status:** Validation and analysis code implemented; no independent human submissions received.

## Submission contract

A reviewer returns one JSON document based on the package's review-template.json. Required top-level fields are submission_version=0.1, a study pseudonym reviewer_id, rubric_version=0.1, a timezone-aware completed_at timestamp, independent_review_confirmed=true, and one record for each of painting-001 through painting-004.

For each image, every rubric dimension must be either:
- rated once with an integer score 1–5 and a non-empty visual-evidence rationale; or
- explicitly listed in missing_dimensions.

A dimension cannot be both rated and marked missing. Duplicate reviewers, duplicate image IDs, unknown IDs, unknown dimensions, incomplete image coverage, and unconfirmed independent review are rejected.

## Validate and analyze

From the repository root, after at least two independent submissions have been received:

```bash
python scripts/analyze_reviewer_submissions.py \
  --submissions submissions/reviewer-a.json submissions/reviewer-b.json \
  --output experiments/reviewer-agreement-v0.1.json
```

The program reports per-reviewer missingness and pairwise, dimension-specific raw agreement and quadratic weighted Cohen's kappa, using pairwise complete ratings. Kappa is null when expected disagreement is zero or there are no paired ratings. It does not impute missing ratings.

## Interpretation limits

- The four-image collection is a pilot convenience sample, not a representative benchmark.
- Four items are far too few for stable reliability estimates or broad claims. Report counts and item-level results; do not present the pilot statistic as definitive.
- Agreement is not validity, expertise, cultural consensus, or artistic quality.
- The rubric remains proposed and not expert-validated.
- Synthetic unit-test fixtures verify code paths only. They are not human reviews and must never enter an empirical results table.
- Preserve original reviewer submissions unchanged and record their hashes before any adjudication. Adjudicated values, if later produced, must be separate records with provenance.
- Do not assign evaluation splits or tune painting generation against this pilot set until a larger sampling plan and held-out evaluation design are approved.
