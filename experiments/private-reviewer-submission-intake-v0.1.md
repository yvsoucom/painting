# Private Reviewer Submission Intake v0.1

**Status:** Implemented and tested; no real reviewer submissions received.

## Privacy and storage

Reviewer submissions contain study pseudonyms and judgments. Keep them outside the public repository. The repository .gitignore excludes private/reviewer_submissions/, the private catalog identity key, and generated reviewer ZIP output. Do not commit original reviewer JSON, contact details, or the alias-to-object key.

## Intake

After receiving independent reviewer JSON files through an agreed private channel, validate and preserve them locally:

```bash
python scripts/intake_reviewer_submissions.py \
  --submissions incoming/reviewer-a.json incoming/reviewer-b.json
```

The command validates every file before writing any submission, requires unique pseudonymous reviewer IDs, rejects duplicate intake, preserves the exact original bytes, and records SHA-256, byte size, original filename, storage path, and UTC acceptance time in a private intake manifest. Existing reviewer files are never overwritten.

The intake manifest and raw submissions default to private/reviewer_submissions/ and are ignored by Git. Back them up using the research team's approved private storage process. Do not put reviewer contact information in reviewer_id or any annotation field.

## Analysis

Once at least two independent submissions are accepted, use scripts/analyze_reviewer_submissions.py as described in experiments/reviewer-submission-analysis-v0.1.md. Keep raw records immutable; any adjudication or corrected transcription must be stored as a separate, provenance-linked record.
