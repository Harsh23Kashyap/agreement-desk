# Agreement Desk findings

This secondary analysis describes the published predictions in Lee, Gattupalli,
Arroyo and O'Connor (2026), *LLM-As-An-Assessor*, AIME-Con Works in Progress,
pp.289–297. Source: https://aclanthology.org/2026.aimecon-wip.37/

The fixed ten-model unanimity gate emits11 of26 behavior decisions, with2 errors
among those11. It abstains on15. Fraction Pong contributes3 emitted decisions,
none wrong; Square Roots contributes8 emitted decisions,2 wrong. The wrong cases
are Square Roots text output (false positive) and button input (false negative).

Strict majority emits all26 and has6 errors. The frontier source control has4,
the paper's rich-game winner5, always-present11 and always-absent15 errors, each
on26 answers. Majority restricted to the11 unanimity-accepted cases has the exact
same2 errors: there is no matched-coverage advantage to claim.

All1023 nonempty subsets of the ten-model pool retain the same two shared wrong
unanimous cases. This exhaustive committee census is a deterministic extension
of the published matrix, not1023 independent experiments. The authors already
identified those shared errors; no novelty or blind discovery is claimed.

Both pooled source confusion matrices and23 rounded model F1/kappa pairs match
the paper. A separate column transcription and integer-count checker validates
all26 cases and1023 committees and rejects3 planted mutations. It was written by
the same author; there is no external or blind review. Same-environment replay
in a fresh directory is byte-identical, not a new model replication.

The paper's resolved human coding is the reference, not independent truth. Two
games cannot establish general accuracy or classroom usefulness. No original game
JSON, participant data, response logs or checkpoint execution was acquired. No
student is graded. Printed model names are retained only as source labels.
