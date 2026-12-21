import numpy as np, scipy, matplotlib, matplotlib.pyplot as plt, cv2

print("numpy version:", np.__version__)
print("scipy version:", scipy.__version__)
print("matplotlib version:", matplotlib.__version__)
print("opencv version:", cv2.__version__)

t = np.linspace(0, 2 * np.pi, 200)
y = np.sin(t)

plt.plot(t, y)

plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.title("Sine Wave")

plt.show()
