# Data Drift Detection - Sugarcane Irrigation
reference = [60, 65, 70, 62, 68]


def detect_drift(new):
    ref_mean = sum(reference) / len(reference)
    new_mean = sum(new) / len(new)
    drift = abs(ref_mean - new_mean)

    print('Reference Mean:', ref_mean)
    print('New Mean:', new_mean)
    print('Difference:', drift)

    if drift > 10:
        print('Data Drift Detected')
    else:
        print('No Data Drift')


print('Case 1: With Drift')
detect_drift([30, 35, 40, 32, 38])

print('\nCase 2: Without Drift')
detect_drift([61, 64, 69, 63, 68])
