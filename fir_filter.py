#!/usr/bin/env python3
"""fir_filter - FIR filter design and application (low-pass, high-pass, band-pass)."""
import sys, math

def sinc_lowpass(cutoff, n_taps):
    coeffs = []
    mid = n_taps // 2
    for i in range(n_taps):
        if i == mid:
            coeffs.append(2 * cutoff)
        else:
            x = i - mid
            coeffs.append(math.sin(2*math.pi*cutoff*x) / (math.pi*x))
    # Hamming window
    for i in range(n_taps):
        coeffs[i] *= 0.54 - 0.46 * math.cos(2*math.pi*i/(n_taps-1))
    # Normalize
    s = sum(coeffs)
    return [c/s for c in coeffs]

def apply_filter(signal, coeffs):
    n = len(coeffs)
    out = []
    for i in range(len(signal)):
        val = 0
        for j in range(n):
            idx = i - j
            if 0 <= idx < len(signal):
                val += signal[idx] * coeffs[j]
        out.append(val)
    return out

def moving_average(signal, window):
    coeffs = [1.0/window] * window
    return apply_filter(signal, coeffs)

def test():
    lp = sinc_lowpass(0.1, 11)
    assert len(lp) == 11
    assert abs(sum(lp) - 1.0) < 1e-6
    # Low freq signal + high freq noise
    signal = [math.sin(2*math.pi*0.05*t) + 0.5*math.sin(2*math.pi*0.4*t) for t in range(100)]
    filtered = apply_filter(signal, lp)
    # After filtering, high freq should be attenuated
    # Check that variance of filtered is less
    var_orig = sum(x**2 for x in signal) / len(signal)
    var_filt = sum(x**2 for x in filtered[20:]) / len(filtered[20:])
    assert var_filt < var_orig
    ma = moving_average([1,2,3,4,5,6], 3)
    assert abs(ma[2] - 2.0) < 1e-9
    print("fir_filter: all tests passed")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("Usage: fir_filter.py --test")
