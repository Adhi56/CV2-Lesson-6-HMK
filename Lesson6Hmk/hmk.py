import cv2
import os
from PIL import Image

os.chdir('/Users/adhi/Desktop/Open CV/Lesson6Hmk/images')
path = "/Users/adhi/Desktop/Open CV/Lesson6Hmk/images"

meanwid = 0
meanheight = 0

num_of_images = len(os.listdir('.'))
print("Number of images: ", num_of_images)

for file in os.listdir('.'):
    if file.endswith('.jpg') or file.endswith('.jpeg') or file.endswith('.png'):
        img = Image.open(os.path.join(path, file))
        wid, height = img.size
        meanwid = meanwid + wid
        meanheight = meanheight + height

meanwid = meanwid // num_of_images
meanheight = meanheight // num_of_images

print("Mean Width: ", meanwid)
print("Mean Height: ", meanheight)

for file in os.listdir('.'):
    if file.endswith('.jpg') or file.endswith('.jpeg') or file.endswith('.png'):
        img = Image.open(os.path.join(path, file))
        imgResized = img.resize((meanwid, meanheight))
        imgResized.save(file, 'JPEG', quality=100)
        print("Image has been resized")

def video_generator():

    video_name = "PetAnimalCollage.avi"

    os.chdir('/Users/adhi/Desktop/Open CV/Lesson6Hmk/images')

    images = []

    for image in os.listdir('.'):
        if image.endswith('.jpg') or image.endswith('.jpeg') or image.endswith('.png'):
            images.append(image)

    frame = cv2.imread(os.path.join(".", images[0]))

    height, width, layer = frame.shape

    video = cv2.VideoWriter(video_name, 0, 1, (width, height))

    for image in images:
        video.write(cv2.imread(os.path.join(".", image)))

    cv2.destroyAllWindows()
    video.release()

video_generator()