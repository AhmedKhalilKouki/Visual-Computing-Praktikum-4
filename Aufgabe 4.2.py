import cv2
import numpy as np

#1. Laden des Bildes "yoshi.png"

img = cv2.imread("yoshi.png")


# überprüfen, ob das Bild korrekt geladen wurde
if img is None:
    print("Das Bild konnte nicht geladen werden. Bitte überprüfen, ob das Bild im Verteichnis vorhanden ist.")
else:
    #cv2.imshow("image", img)
    #cv2.waitKey(0)
    #cv2.destroyAllWindows()

    #2. Ausgabe von der Breite, Höhe und Anzahl der Farbkanäle auf der Konsole
    height, width, channels = img.shape
    print(f"Bildbreite: {width}")
    print(f"Bildhöhe: {height}")
    print(f"Anzahl der Farbkanäle: {channels}")

    #3. Ändern des Bilddatenformats auf Fließkomma
    #img_float = img/255 () # Implicit Type Conversion (Most Concise)
    img_float = img.astype(np.float32)/255

    #4. Anzeige des Bildes, bis eine Taste gedrückt wird (sowohl als uint8 als auch als Float)
    #4.1 Anzeige des Bildes (uint8)
    cv2.imshow("image (uint8)", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    #4.2 Anzeige des Bildes (Float)
    cv2.imshow("image (float32)", img_float)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
