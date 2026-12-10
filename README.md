# Experiment 12.1 - Data Drift Detection

## Aim
Detect data drift for a Sugarcane Irrigation Prediction application by comparing reference soil moisture data with incoming data using a simple statistical method.

## Requirements
Python 3 and Git (for cloning). No external Python libraries are required.

## Run
After cloning the repository and entering its directory, run:

```bash
python drift.py
```

Use `python3 drift.py` if your system uses the `python3` command.

## Method
1. Define reference and incoming sample soil moisture data.
2. Calculate the means of both datasets.
3. Calculate the absolute difference between the means.
4. If the difference exceeds 10 percentage points, report data drift.

The data are synthetic and the threshold is selected for demonstration. This is an input-monitoring example, not a trained irrigation model or a formal statistical hypothesis test. Mean comparison cannot detect all distribution changes.

## Expected output
```text
Case 1: With Drift
Reference Mean: 65.0
New Mean: 35.0
Difference: 30.0
Data Drift Detected

Case 2: Without Drift
Reference Mean: 65.0
New Mean: 65.0
Difference: 0.0
No Data Drift
```

## Result
Data drift and no-drift scenarios are demonstrated using soil moisture mean comparison.
