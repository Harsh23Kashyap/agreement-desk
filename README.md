# Agreement Desk

An interactive evidence explorer and bounded secondary analysis of the published
predictions in *LLM-As-An-Assessor* (Lee et al.,2026), coauthored by Ivon Arroyo.
https://aclanthology.org/2026.aimecon-wip.37/

Inspect per-behavior votes, distinguish abstentions from negative labels, compare
coverage and errors, and explore all1023 committees of a fixed ten-model pool.
The two-game source sample does not establish future classroom performance.

Run with Python3 standard library:

```
python3 run.py
python3 check.py
python3 build.py
python3 -m http.server 62521 --directory website
```

No inference or network access is required for the study. Source predictions are
manually transcribed with attribution. The paper PDF and figures are not bundled.
See PROTOCOL.md, READING.md, FINDINGS.md, DESIGN.md and QUALITY.md for provenance,
registered boundaries and observed QA. This independent project has no university
or author endorsement. No student-level data is present.
