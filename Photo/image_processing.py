import cv2
image = cv2.imread("./1.jpeg")   #this line is to read the image by giving its path

"""gimage = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)  #to change the color of image 

bimage = cv2.cvtColor(image,cv2.COLOR_BGR2RGBA)

while True:
    cv2.imshow("File", image) 
    cv2.waitKey(100)  # this line is to show image
    cv2.imshow("File", gimage)
    cv2.waitKey(100)
    cv2.imshow("File", bimage)
    cv2.waitKey(100)  #this line to stop image"""

rimage = cv2.rectangle(image,(100,80),(150,200),(0,0,255),3)
cv2.imshow("image",rimage)
cv2.waitKey(0)             

    


