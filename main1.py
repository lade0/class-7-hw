#what is this task about?
# intro to computa vision
import cv2

#load da image
image=cv2.imread("OIP.jpeg")

# convert image to greyscale like back in my day
grey_img=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

# resize da gray scale IMAGE
resize_img=cv2.resize(grey_img,(224,224))
resize_img2=cv2.resize(grey_img,(440,440))
resize_img3=cv2.resize(grey_img,(612,612))

#display the image in a window in my house
cv2.imshow("man sent back to his times",resize_img)
cv2.imshow("6 foot man sent back to his times",resize_img2)
cv2.imshow("6 foot 7 man sent back to his time and he keeps growing taller",resize_img3)

# wate for ay key press
cv2.waitKey(0)




#close the window as it's cold outside
cv2.destroyAllWindows()