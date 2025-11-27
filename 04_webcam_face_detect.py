import cv2
face = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
cap = cv2.VideoCapture(0)
while True:
    r, f = cap.read()
    if not r:
        break
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
    boxes = face.detectMultiScale(g,1.3,5)
    for x,y,w,h in boxes:
        cv2.rectangle(f,(x,y),(x+w,y+h),(0,255,0),2)
    cv2.imshow('cam',f)
    if cv2.waitKey(1)&0xFF==ord('q'):
        break
cap.release()
cv2.destroyAllWindows()