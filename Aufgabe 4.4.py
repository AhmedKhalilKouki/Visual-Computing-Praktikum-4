import cv2
import numpy as np

# -- 1) Bilder laden und in Fließkommazahlen umwandeln
source_img = cv2.imread("FigSource.png")
target_img = cv2.imread("FigTarget.png")

# -- Überprüfen, ob die Bilder erfolgreich geladen wurden
if source_img is None or target_img is None:
    print("Fehler: Eines der Bilder konnte nicht gefunden werden.")
else:
    # -- Umwandeln in Fließkommazahlen im Bereich von 0 bis 1
    source_float = source_img.astype(np.float32)/255.0
    target_float = target_img.astype(np.float32)/255.0
    print(".. Bilder erfolgreich in Fließkommazahlen umgewandelt.")

    # -- 2) In den Lab-Farbraum konvertieren
    source_lab = cv2.cvtColor(source_float, cv2.COLOR_BGR2LAB)
    target_lab = cv2.cvtColor(target_float, cv2.COLOR_BGR2LAB)
    print(".. Bilderkonvertierung in Lab erfolgreich.")

    # -- Mittelwerte und Standardabweichungen berechnen (Vorbereitung für Aufgabe 3)
    source_mean, source_std = cv2.meanStdDev(source_lab)
    target_mean, target_std = cv2.meanStdDev(target_lab)
    print("Mittelwerte und Standardabweichungen erfolgreich berechnet.")

