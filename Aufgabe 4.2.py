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

    #5. Einzeichnen eines roten Quadrats mit 10x10 Pixeln in die Mitte des Bildes.

    # 1. Bildabmessungen abrufen
    height, width, channels = img.shape

    # 2. Größe des Quadrats festlegen
    square_size = 10

    # 3. Mittelpunkt des Bildes berechnen
    center_x = width // 2
    center_y = height // 2

    # 4. Die obere linke und untere rechte Ecke des Quadrats bestimmen
    top_left = (center_x - square_size // 2, center_y - square_size // 2)
    bottom_right = (center_x + square_size // 2, center_y + square_size // 2)

    # 5. Das rote Quadrat auf das Bild zeichnen
    #    - Farbe ist (0, 0, 255) für Rot im BGR-Format
    #    - Dicke ist -1, um das Quadrat auszufüllen
    cv2.rectangle(img, top_left, bottom_right, (0, 0, 255), -1)

    # Das Ergebnis anzeigen
    cv2.imshow("Bild mit rotem Quadrat", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    #6. Ersetzen jeder 5. Zeile durch schwarze Pixel
    img[::5, :] = 0

    # Das modifizierte Bild anzeigen
    cv2.imshow("Jede 5. Zeile schwarz", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    #7. Speichern des Bildes auf der Festplatte
    cv2.imwrite("saved_yoshi.png", img)

    print("Das Bild wurde erfolgreich als 'saved_yoshi.png' gespeichert.")