import cv2
import numpy as np

# 1. Callback-Funktion definieren
# diese Funktion wird jedes Mal aufgerufen, wenn sich der Slider-Wert ändert.
# Der neue Wert des Sliders wird ihr als Argument übergeben.
def update_hue(h_value):
    # WICHTIG: Eine Kopie des HSV-Bildes erstellen, um das Original nicht zu verändern.
    hsv_copy = hsv_img.copy()

    # Den neuen H-Wert aus dem Schieberegler auf die maskierten Bereiche anwenden
    hsv_copy[mask_img == 255, 0] = h_value

    # Das modifizierte Bild zurück in den BGR-Farbraum konvertieren
    mod_img = cv2.cvtColor(hsv_copy, cv2.COLOR_HSV2BGR)

    # Das Bild im Fenster aktualisieren
    cv2.imshow("Modified Image", mod_img)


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
    # diese Variable wird in der Callback-Funktion verwendet
    hsv_img = cv2.cvtColor(yoshi_img, cv2.COLOR_BGR2HSV)

    print("Bild erfolgreich in den HSV-Farbraum konvertiert.")

    # 2. Ein Fenster mit einem festen Namen erstellen
    window_name = "Modified Image"
    cv2.namedWindow(window_name)

    # 3. Den Schieberegler (Trackbar) erstellen und an das Fenster binden
    # Parameter: (Name des Reglers, Name des Fensters, Startwert, Endwert, Callback-Funktion)
    # der H-Wert in OpenCV geht von 0 bis 179.
    initial_h_value = 120
    cv2.createTrackbar("H-Wert", window_name, initial_h_value, 179, update_hue)

    # Die Callback-Funktion einmal manuell aufrufen, um das Startbild anzuzeigen
    update_hue(initial_h_value)

    # Warten, bis eine Taste gedrückt wird, um das Programm zu beenden
    cv2.waitKey(0)
    cv2.destroyAllWindows()