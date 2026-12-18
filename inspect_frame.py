import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

path = "test.png"   # change to your file's name

frame = np.array(Image.open(path).convert("L"))   # load the image as a NumPy array

print("Shape:", frame.shape)
print("Min intensity:", frame.min())
print("Max intensity:", frame.max())

plt.imshow(frame, cmap="inferno")
plt.axis("off")
plt.savefig("thermal_view.png")

print("Bright pixels:", (frame > 200).sum())
