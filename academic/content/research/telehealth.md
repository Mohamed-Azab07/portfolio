---
title: Continuous authentication in telehealth
weight: 3
label: Applied security
description: How much evidence does a remote monitoring system need before it can verify a patient?
---
During a remote monitoring session, a device can collect many heartbeats after the initial sign-in. Each new beat offers evidence about who is wearing the sensor.

## Time and reliability

Waiting for more beats can stabilize the decision, but it also delays verification. I study this trade-off by considering the time to a decision alongside the rates of false acceptance and false rejection.

In my telehealth study I used ECG-ID recordings from 90 people. Evaluating a deployed system would also require testing across devices and recording sessions.
