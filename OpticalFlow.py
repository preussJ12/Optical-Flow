#===============================================
# NAME: Joshua Preuss
# DATE: 4/11/2024
# CLASS: CSC 340-001
#===============================================
import cv2
import numpy as np
import math

def main():
    imgname = "sphere1.jpg"
    imgname2 = "sphere2.jpg"
    # read in an image in opencv
    image = cv2.imread(imgname,0)
    image2 = cv2.imread(imgname2,0)
    print("Frames Loaded")

    # get size of an image
    numRows = image.shape[0] # height of image
    numCols = image.shape[1] # width of image
    print("size:", numRows, numCols)

    # Create empty images
    gradientImY = np.zeros( (numRows,numCols), np.float32)
    gradientImX = np.zeros( (numRows,numCols), np.float32)
    gradientImT = np.zeros( (numRows,numCols), np.float32)
    gradientImXX = np.zeros( (numRows,numCols), np.float32)
    gradientImXY = np.zeros( (numRows,numCols), np.float32)
    gradientImYY = np.zeros( (numRows,numCols), np.float32)
    gradientImXT = np.zeros( (numRows,numCols), np.float32)
    gradientImYT = np.zeros( (numRows,numCols), np.float32)

    # iterate over every pixel
    # Solve for Iy image
    for i in range(numRows-1): #height of image, y coordinates
        for j in range(numCols): # width of image, x coordinates
            gradientImY[i][j] = (int(image[i+1][j]) - int(image[i-1][j]))
    # Solve for Ix image
    for i in range(numRows): 
        for j in range(numCols-1): 
            gradientImX[i][j] = (int(image[i][j+1]) - int(image[i][j-1]))

    for i in range(numRows):
        for j in range(numCols):
            gradientImT[i][j] = (int(image2[i][j]) - int(image[i][j]))
    # Find IxIx, IyIy, IxIy, IxIt, and IyIt
    for i in range(numRows):
        for j in range(numCols): 
            gradientImXX[i][j] = int(gradientImX[i][j]) * int(gradientImX[i][j])
            gradientImYY[i][j] = int(gradientImY[i][j]) * int(gradientImY[i][j])
            gradientImXY[i][j] = int(gradientImX[i][j]) * int(gradientImY[i][j])
            gradientImXT[i][j] = int(gradientImX[i][j]) * int(gradientImT[i][j])
            gradientImYT[i][j] = int(gradientImY[i][j]) * int(gradientImT[i][j])
    # Create new images to store the u, v, magnitude, and final color-coded flow values
    uIm = np.zeros( (numRows,numCols), np.float32)
    vIm = np.zeros( (numRows,numCols), np.float32)
    mag = np.zeros( (numRows,numCols), np.float32)
    colors = np.zeros( (numRows,numCols, 3), np.float32)

    # Loop through all pixels
    for i in range( numRows-10): 
        for j in range( numCols-10):
            IxIx = 0
            IyIy = 0
            IxIy = 0
            IxIt = 0

            IyIt = 0
            # Geting values of pixels in area around current pixel
            # and sutbtracting them from current pixel
            for di in range(-10, 11):
                for dj in range(-10,11):
                    IxIx += (int(gradientImXX[i + di][j + dj]))
                    IyIy += (int(gradientImYY[i + di][j + dj]))
                    IxIy += (int(gradientImXY[i + di][j + dj]))
                    IxIt += (int(gradientImXT[i + di][j + dj]))
                    IyIt += (int(gradientImYT[i + di][j + dj]))
            #Create matrix using IxIx IxIx and IxIy values
            G = [[IxIx,IxIy],[IxIy,IyIy]]

            # Calculate determinate
            DetG = (G[0][0] * G[1][1]) - (G[1][0] * G[0][1])

            if DetG != 0:

                # Calculate values for u, v, and magnitude
                u = (((-1*(IyIy))*(IxIt)) + (IxIy*IyIt))/DetG
                v = ((IxIy)*(IxIt) - (IxIx)*(IyIt))/DetG
                magnitude = math.sqrt((u*u)+(v*v))

                uIm[i][j] = u
                vIm[i][j] = v
                mag[i][j] = magnitude

    for i in range( numRows):
        for j in range( numCols):

            # Calculate value for theta
            theta = math.atan2(vIm[i][j], uIm[i][j])

            # Calculate blue and green color values using the angle calculated in theta
            blue = int(255 * ((theta + math.pi)/(2 * (math.pi))))
            green = 255 - blue
            colors[i][j] = (mag[i][j]*blue, mag[i][j]*green, 0)
    
            
            
    # Display images       
    cv2.imshow("This is an image",image)

    cv2.imshow("IY image", gradientImY/255.0)
    cv2.imshow("IX image", gradientImX/255.0)
    cv2.imshow("IXX image", gradientImXX/255.0)
    cv2.imshow("IYY image", gradientImYY/255.0)
    cv2.imshow("IXY image", gradientImXY/255.0)
    cv2.imshow("IT image", gradientImT/255.0)
    cv2.imshow("XT image", gradientImXT/255.0)
    cv2.imshow("YT image", gradientImYT/255.0)
    cv2.imshow("u", uIm)
    cv2.imshow("v", vIm)
    cv2.imshow("Magnitude image", mag)
    cv2.imshow("Color Visualization", colors/255.0)
    cv2.waitKey(0) #pause program, proceed when you hit "enter"
    cv2.destroyAllWindows() #closes all windows created with imhsow

    # Save images
    cv2.imwrite("GradientY.png", gradientImY)
    cv2.imwrite("GradientX.png", gradientImX)
    cv2.imwrite("GradientXX.png", gradientImXX)
    cv2.imwrite("GradientYY.png", gradientImYY)
    cv2.imwrite("GradientXY.png", gradientImXY)
    cv2.imwrite("initial.png", image)
    
    cv2.imwrite("GradientT.png", gradientImT)
    cv2.imwrite("GradientXT.png", gradientImXT)
    cv2.imwrite("GradientYT.png", gradientImYT)
    cv2.imwrite("uImage.png", uIm *255.0)
    cv2.imwrite("vImage.png", vIm*255.0)
    cv2.imwrite("uvMag.png", mag*255.0)
    cv2.imwrite("ColorVis.png", colors)





if __name__ == "__main__":
    main()



