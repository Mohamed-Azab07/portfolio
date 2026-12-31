---
title: ECGAuthNet
weight: 1
label: Signal processing
description: What happens when a heartbeat is longer than the model’s input window?
code: https://github.com/Mohamed-Azab07/Adaptive-convolutional-neural-network-for-robust-ECG-based-biometric-authentication
---
A fixed window can cut off part of a long heartbeat or include part of the next one. ECGAuthNet lets the duration of the input vary while keeping the size of the learned representation fixed.

## From waveform to identity

The pipeline denoises the ECG, detects R peaks and uses their spacing to define segments. A convolutional network extracts local features. Segment-based max pooling then summarizes those features for classification.

The comparison uses the [ECG-ID database](https://physionet.org/content/ecgiddb/1.0.0/) and includes fixed windows, cropping and padding, and resampling. A separate comparison changes the pooling method to isolate its contribution.
