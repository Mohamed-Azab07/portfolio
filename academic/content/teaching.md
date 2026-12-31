---
title: Teaching
description: Research methodology at ITMO University.
---
## Research Methodology

*ITMO University · Методология научных исследований*

I’ve taught this eight-lecture course twice. One question connects my teaching and my research. How do you design an experiment that actually tests the claim you want to make?

### An example from biometrics

Suppose a model recognizes people from short ECG recordings. If neighboring heartbeats appear in both training and test sets, the model may be recognizing the recording session. How could we tell?

1. State the claim precisely. Can the system verify an enrolled person on a later visit?
2. Separate recording sessions before extracting individual beats.
3. Choose a decision threshold on validation data and keep it fixed for testing.
4. Report how often the system rejects the right person and accepts the wrong one.

The choice of test data determines how far the conclusion can travel beyond the experiment.
