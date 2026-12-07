# Agreement Desk: registered secondary analysis

Registered 7 December 2026 after reading the paper, inspecting both figures, and
transcribing the numeric cells, before executing the ensemble analysis. The
authors already report shared errors on text output and button input. Those
failure candidates are therefore known, not blind predictions. No novelty,
independent model replication or held-out generalization is claimed.

Source cohort: every numeric prediction in Figure1, with the resolved human
reference. All 13 behaviors in both games are retained. There are11 usable model
columns in Fraction Pong and12 in Square Roots. No n/r response is converted to0.
The primary ensemble fixes the ten open-model IDs listed in inputs.json, all of
which have published outputs on both games. Frontier and Phi predictions remain
available as source controls; Phi is excluded from the common committee because
its rich-game output was unavailable. No model is selected after scoring.

Baseline reproduction: reconstruct each full figure's pooled confusion matrix
and each model's F1 and Cohen kappa against published Table2, allowing only the
table's stated two-decimal rounding. Resolve a mismatch by checking the original
figure, preserving any initial transcription and failure, never by adjusting a
cell solely to fit a metric.

Primary extension: a unanimity gate emits1 if all ten committee members say1,
emits0 if all say0, and abstains otherwise. The fixed question is whether every
emitted decision agrees with the resolved human reference. Report numerator and
denominator for coverage, errors among emitted decisions, false-positive and
false-negative cases, separately by game and pooled across all26 behavior cases.
Success for the zero-error question requires no wrong emitted decisions; any
wrong emitted decision is a negative result. Abstention is not coded as a
negative behavior label.

Controls: strict majority (>half yes) with ties abstaining; always-present and
always-absent labels; the paper's frontier baseline; Gemma4, selected using the
paper's rich-game ranking and explicitly not an unseen model-selection rule.
Also compare majority restricted to the unanimity-accepted set: it must match
the unanimity outputs, so no matched-coverage classifier advantage is claimed.

Registered robustness extension: enumerate all1023 nonempty subsets of the same
ten-model pool. For each, apply the same unanimity gate to every behavior case.
Record any cases wrong and emitted for every subset. This is an exhaustive
committee census, not1023 independent experiments. Stop after every subset and
every26-case projection. No seeds, model calls, paid API or inference runtime.

No confidence intervals or inferential p values: there are only two source games,
the behavior cases are dependent, and both were inspected. Results describe the
published predictions and these decision rules, not future student work or teacher
feedback quality. Gold-coder disagreement and unavailable artifacts stay beside
the claims. No classroom grading or actual student decision is performed.

Independent checker: use a separate column-oriented transcription/checking
implementation, reconstruct source counts and rounded Table2 scores, independently
enumerate consensus outputs and all committees, validate every saved case and
denominator, and reject planted changes/missing cases. Repeat in a clean directory
and distinguish same-environment replay from a new model reproduction.

Application: open an actual saved behavior case, see each published vote and the
reference label, compare majority and unanimity/abstention, inspect a shared error
and export the case with paper/figure/row/column provenance. Any live browser rule
calculation must be labelled as such. It must never imply new model inference.
