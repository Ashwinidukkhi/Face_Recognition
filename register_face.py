import cv2

name = input("Enter your name: ")

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    cv2.imshow("PrAshess S to Save Face", frame)

    key = cv2.waitKey(1)

    if key == ord('s'):
        cv2.imwrite(f"images/{name}.jpg", frame)
        print(f"Face saved as images/{name}.jpg")
        break

cap.release()
cv2.destroyAllWindows()