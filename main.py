import cv2
image=cv2.imread('example.jpg')
cv2.namedWindow('loaded image',cv2.WINDOW_NORMAL)
cv2.resizeWindow('loaded image', 80,50)
cv2.imshow('image',image)
cv2.waitKey(0)
cv2.destroyAllWindows()
print(f"image dimensions:[image.shape]")