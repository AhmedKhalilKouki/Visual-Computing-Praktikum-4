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

    # Übertragen des Bildes vom BGR-Farbraum in den HSV-Farbraum
    hsv_img = cv2.cvtColor(yoshi_img, cv2.COLOR_BGR2HSV)

    print("Bild erfolgreich in den HSV-Farbraum konvertiert.")


    #H-Wert für weiße Pixel in der Maske ändern
    hsv_img[mask_img == 255,0] = 125  #Ein H-Wert von 120 entspricht in OpenCV einem Blau/Lila-Ton

    # Das Bild wieder in den BGR konvertieren
    mod_img = cv2.cvtColor(hsv_img, cv2.COLOR_HSV2BGR)

    # Das Bild anzeigen
    cv2.imshow("Modified image", mod_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()