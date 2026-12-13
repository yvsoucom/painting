# Expanded Blinded Human Review Pack v0.2

**Status:** Workflow implemented; hosted package generation pending. No independent human ratings have been received.

## Scope

The v0.2 workflow creates a catalog-blinded package for ten Met landscape images in a fixed, documented order:

1. The four checksum-verified v0.1 reference images.
2. The six v0.2 candidates, reacquired from the Met object API after confirming the object ID and `isPublicDomain=true`.

The workflow does not modify either source manifest or commit acquired image binaries. It combines the two acquired manifests in a temporary runner file, verifies the ten unique records, and passes that ordered manifest to the existing checksum-verifying package builder. Reviewer aliases are assigned as `painting-001` through `painting-010`.

## Artifact and identity key

The workflow `.github/workflows/prepare-expanded-review-pack.yml` uploads only `blinded-painting-review-pack-v0.2.zip` as a 30-day Actions artifact. The alias-to-catalog identity key is written to a separate ephemeral runner path and is not uploaded. The workflow checks that the ZIP contains exactly ten images and ten template rows and that the identity key is not in the archive.

The package is catalog-blinded, not guaranteed anonymous. Reviewers may recognize works, inscriptions, seals, or external images. Reviewers should disclose recognition and not search for identities before submitting independent ratings.

## Submission intake

The intake function already accepts an explicit expected image-ID set. Its CLI now documents that the supplied reference manifest must match the package's exact image order and count. For this v0.2 package, provide a merged acquired manifest with the same ten-item order and use:

```bash
python scripts/intake_reviewer_submissions.py \
  --submissions incoming/reviewer-a.json incoming/reviewer-b.json \
  --reference-manifest private/review-pool-v0.2.json
```

The workflow's temporary merged manifest is not automatically published. The coordinator must retain the exact ordered manifest alongside the private identity key in approved private storage if later intake is expected. Never expose the identity key to reviewers.

## Interpretation limits

Ten images are still a small convenience sample, not a representative benchmark. No development/validation/test split is assigned. Do not tune notation or rendering against these references and then describe them as held-out evaluation data. The rubric remains proposed and not expert-validated. Synthetic tests are software fixtures, not human observations or empirical ratings.
