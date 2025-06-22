import cv2
import numpy as np


# Laden des Yoshi-Bildes (als Farbbild)
yoshi_img = cv2.imread("yoshi.png")

# Laden der zugehörigen Maske als Graustufenbild
mask_img = cv2.imread("mask.png", cv2.IMREAD_GRAYSCALE)

# Überprüfen, ob beide Bilder erfolgreich geladen wurden
if yoshi_img is None or mask_img is None:
    print("Ein oder beide Bilder konnten nicht geladen werden.")
else:
    print("Yoshi-Bild und Maske erfolgreich geladen.")