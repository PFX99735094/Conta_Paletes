import cv2
import numpy as np

larguraPalete = 200
alturaPalete = 200
offset= 10
linha = 200
contagem = []
palete = 0
def calculoCentro(x,y,w,h):
    a = int(w/2)
    b = int(h/2)
    cx = x + a
    cy = y + b
    return cx, cy

camera = cv2.VideoCapture('video.mp4')

backGround = cv2.createBackgroundSubtractorMOG2()
while True:

    check, img = camera.read()
    imgCinza = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
    tirarFundo = backGround.apply(imgCinza)
    val,imgThreshold = cv2.threshold(tirarFundo, 200,255,cv2.THRESH_BINARY)
    imgBlur = cv2.medianBlur(imgThreshold,5)
    imgOpen = cv2.morphologyEx(imgBlur,cv2.MORPH_OPEN,(5,5))
    kernel = np.ones((5,5), np.int8)
    imgDilatada = cv2.dilate(imgOpen,kernel, iterations=2)
    imgClose = cv2.morphologyEx(imgDilatada, cv2.MORPH_CLOSE, (5, 5))

    contornos, validacao = cv2.findContours(imgClose, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    #cv2.line(img,(70,100),(250,100),(255,255,0),3)
    #cv2.line(img,(69,65),(250,65),(255,0,0),2)
    #cv2.line(img, (69, 135), (250, 135), (255, 0, 0), 2)
    cv2.line(img, (200, 250), (600, 250), (255, 0, 0), 2)
    #dim = cv2.selectROI(img)
    #print(dim)
    indice = 0
    for contorno in contornos:
        (x,y,w,h)= cv2.boundingRect(contorno)
        validarPalete = (w >= larguraPalete) and (h >= alturaPalete)
        if not validarPalete:
            continue

        area = cv2.contourArea(contorno)
        if int(area) > 100: #ingnora os pequenos pontos
            centro = calculoCentro(x,y,w,h)
            cv2.putText(img,str(indice),(x+5,y+15),cv2.FONT_HERSHEY_SCRIPT_SIMPLEX,0.5,(0,255,255),2)

            cv2.circle(img, centro,4,(0,0,255),-1)
            cv2.rectangle(img,(x,y),(x+w,y+h), (0,255,0),2)

            indice +=1


    if cv2.waitKey(30) & 0xff == ord('q'):
        break

    cv2.imshow('img', img)
    cv2.imshow('close', imgClose)

cv2.release()
cv2.destroyAllWindons()