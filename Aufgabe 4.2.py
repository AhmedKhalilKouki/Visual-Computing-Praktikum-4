import cv2
import numpy as np

#1. Laden des Bildes "yoshi.png"

img = cv2.imread("yoshi.png")


# überprüfen, ob das Bild korrekt geladen wurde
if img is None:
    print("Das Bild konnte nicht geladen werden. Bitte überprüfen, ob das Bild im Verteichnis vorhanden ist.")
else:

    #2 Ausgabe von die Breite, Höhe und Anzahl der Farbkanäle auf der Konsole
    height, width, channels = img.shape
    print(f"Bildbreite: {width}")
    print(f"Bildhöhe: {height}")
    print(f"Anzahl der Farbkanäle: {channels}")