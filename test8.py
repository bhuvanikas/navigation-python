import numpy as np
import matplotlib.pyplot as plt

# System Parameters
Vdc = 400          # DC link voltage
f_base = 50        # Rated frequency (Hz)
V_base = 230       # Rated phase voltage
fs = 5000          # Switching frequency (Hz)
t_sim = 0.1        # Simulation time (s)
Ts = 1e-5          # Sampling time

# Time vector
t = np.arange(0, t_sim, Ts)

# Reference frequency sweep (0 → 50 Hz ramp)
freq_ref = np.linspace(0, f_base, len(t))


# V/F Law
V_ref = (V_base / f_base) * freq_ref

# Angle (integral of frequency)
theta = np.cumsum(2 * np.pi * freq_ref * Ts)

# Generate 3-phase sine reference signals
Va_ref = V_ref * np.sin(theta)
Vb_ref = V_ref * np.sin(theta - 2*np.pi/3)
Vc_ref = V_ref * np.sin(theta + 2*np.pi/3)

# Carrier wave (triangular for SPWM)
carrier = 0.5 * (1 + np.sign(np.sin(2 * np.pi * fs * t)))

# Generate PWM signals
Sa = (Va_ref / max(V_ref)) > (carrier - 0.5)
Sb = (Vb_ref / max(V_ref)) > (carrier - 0.5)
Sc = (Vc_ref / max(V_ref)) > (carrier - 0.5)

# Plot results
plt.figure(figsize=(10,8))

plt.subplot(3,1,1)
plt.plot(t, Va_ref, label="Va_ref")
plt.title("Reference Phase Voltage (A)")
plt.ylabel("Voltage (V)")
plt.grid()

plt.subplot(3,1,2)
plt.plot(t[:2000], Sa[:2000], label="PWM A")
plt.title("PWM Signal for Phase A (Zoomed)")
plt.ylabel("Logic Level")
plt.grid()

plt.subplot(3,1,3)
plt.plot(t, freq_ref, label="Freq Ref")
plt.title("Frequency Reference")
plt.xlabel("Time (s)")
plt.ylabel("Frequency (Hz)")
plt.grid()

plt.tight_layout()
plt.show()