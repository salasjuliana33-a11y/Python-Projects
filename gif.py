import imageio.v3 as iio
from PIL import Image
import numpy as np

#use exact file names of images 
filenames = ['bwtigerhawk.jpg', 'bytigerhawk.webp']
#images need to be the same size
size = (600,600)


images = []

for filename in filenames:
  img=Image.open(filename).convert('RGB').resize(size)
  images.append(np.array(img))
 

iio.imwrite('tigerhawks.gif',images, duration = 500, loop = 0)
print("Saved tigerhawks.gif")




