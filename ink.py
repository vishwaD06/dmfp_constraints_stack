import matplotlib
matplotlib.use("TkAgg")

import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import tkinter as tk
from tkinter import filedialog

# -------- File chooser --------
def choose_image_file():
    root = tk.Tk()
    root.withdraw()

    file_path = filedialog.askopenfilename(
        title="Select an image file",
        filetypes=[
            ("Image files", "*.jpg *.jpeg *.png *.tiff *.bmp"),
            ("All files", "*.*")
        ]
    )

    if not file_path:
        raise SystemExit("❌ No file selected. Exiting.")

    return file_path

# -------- Load image --------
filename = choose_image_file()
print("✅ Loaded:", filename)

img_rgb = Image.open(filename).convert("RGB")
img_cmyk = img_rgb.convert("CMYK")

y = np.array(img_cmyk, dtype=np.float32) / 255.0
print("Image shape (H, W, 4):", y.shape)

# -------- Show RGB --------
plt.imshow(img_rgb)
plt.axis("off")
plt.title("Original RGB Image")
plt.show()

# -------- TAC limits --------
ppp = {
    "c_max": 1.0,
    "m_max": 1.0,
    "y_max": 1.0,
    "k_max": 1.0,
    "tac_max": 2.8
}

def ICC_TAClimit_Check(y, ppp, tol=1e-6):
    caps = np.array([
        ppp["c_max"],
        ppp["m_max"],
        ppp["y_max"],
        ppp["k_max"]
    ])

    channel_violation = np.any((y < -tol) | (y > caps + tol), axis=2)
    tac = np.sum(y, axis=2)
    tac_violation = tac > (ppp["tac_max"] + tol)

    return {
        "feasible": not (channel_violation.any() or tac_violation.any()),
        "channel_violation_%": 100 * np.mean(channel_violation),
        "tac_violation_%": 100 * np.mean(tac_violation)
    }

result = ICC_TAClimit_Check(y, ppp)
print("\n📊 TAC CHECK RESULT")
print(result)

# -------- TAC maps --------
tac = np.sum(y, axis=2)

plt.imshow(tac, cmap="inferno")
plt.colorbar(label="Total Ink Coverage")
plt.title("TAC Map")
plt.axis("off")
plt.show()

plt.imshow(tac > ppp["tac_max"], cmap="gray")
plt.title("TAC Violations (White = Violation)")
plt.axis("off")
plt.show()
