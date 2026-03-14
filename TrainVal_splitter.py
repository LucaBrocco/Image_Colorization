import os
import random
import shutil
from pathlib import Path
import tqdm


#Script to move the dataset in two folder, Train and Validation
def SplitDataset(dataDir, trainRatio = 0.8):

   dataPath = Path(dataDir)
   trainPath = dataPath / 'Train'
   valPath = dataPath / 'Val' 

   #Create the directories
   trainPath.mkdir(parents = True, exist_ok = True)
   valPath.mkdir(parents = True, exist_ok = True)

   extension = ('.jpg')
   imgs = [f for f in os.listdir(dataDir) if f.lower().endswith(extension)]

   split_idx = int(len(imgs) * trainRatio)
   trainImages = imgs[:split_idx]
   valImages = imgs[split_idx:]


   for img in tqdm.tqdm(trainImages):
      shutil.move(str(dataPath / img), str(trainPath / img))

   for img in tqdm.tqdm(valImages):
      shutil.move(str(dataPath / img), str(valPath / img))


#Name of the folder with the images
SplitDataset('ColourDataset')



