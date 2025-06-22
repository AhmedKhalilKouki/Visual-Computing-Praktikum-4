import cv2
import numpy as np

#1. Laden des Bildes "yoshi.png"

img = cv2.imread("yoshi.png")


# überprüfen, ob das Bild korrekt geladen wurde
if img is None:
    print("Das Bild konnte nicht geladen werden. Bitte überprüfen, ob das Bild im Verteichnis vorhanden ist.")
else:
    cv2.imshow("image", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()