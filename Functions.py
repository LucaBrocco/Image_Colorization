import numpy as np
import matplotlib.pyplot as plt
import os
import random
from PIL import Image



#plots some images
def PlotImages(imgDir = 'Train', gridSize = (4, 4)):

   #Retrieve all the images in the folder and randomly choose few
   imgs = [f for f in os.listdir(f'ColourDataset/{imgDir}') if f.endswith('.jpg')]

   numImgs = gridSize[0] * gridSize[1]
   sampleImages = random.sample(imgs, numImgs)

   #plots
   fig, axs = plt.subplots(gridSize[0], gridSize[1], figsize = (8, 8))
   axs = axs.flatten()

   for i, imgName in enumerate(sampleImages):
      imgPath = os.path.join(f'ColourDataset/{imgDir}', imgName)
      img = Image.open(imgPath)

      axs[i].imshow(img)
      axs[i].axis('off')

   plt.tight_layout()
   plt.show()