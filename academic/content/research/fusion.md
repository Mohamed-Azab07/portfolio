---
title: Combining ECG and PPG
weight: 2
label: Multimodal biometrics
description: When should a second signal change an authentication decision?
---
An ECG measures electrical activity. A photoplethysmogram (PPG) tracks changes in blood volume using light. A wrist sensor can lose contact during movement, so the two signals may offer very different levels of evidence.

## Research question

I’m investigating how to combine separate match scores when one sensor produces a noisy recording. A useful comparison is to test each sensor alone, then compare simple averaging with a rule that accounts for signal quality.

A central question is when the system should ask for another measurement. Reporting that frequency alongside false accepts and false rejects makes the cost to users visible.
