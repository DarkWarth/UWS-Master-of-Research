# -*- coding: utf-8 -*-
"""
Created on Sun 13/04/2025

@author: Lachlan Dalrymple

This script is designed to take every currently trained model within
the defined directory which contains all the model's that are currently
trained and runs them over all N2C2 files.

It does this through pulling another script called:
Flair_Model_Annotating_Setup

This runs the underlying script but this contains all the information 
which is passed to it, one at a time.

input:
    - parent:   directory (contains script which runs underlying process)
                It also can be used to then access all the trained models.
                It also can be used to access all the txt files which will
                be analysised.
"""

import os, time

# Changes directory to load Flair_Model_Annotating_Setup.
parent = os.getcwd()
parent = parent.rsplit("\\", 1)[0]
import Flair_Model_Annotating_Setup

os.chdir(parent)

# Load all models and just gets their name.
Model_Folder = [x[0] for x in os.walk(parent + r"\resources\taggers")]
for Model in Model_Folder:
    if Model.endswith("taggers"):
        Model_Folder.remove(Model) # removes any folder ending with "taggers"

for Model in range(0, len(Model_Folder)):
    Model_Name = Model_Folder[Model].split("\\")[-1] # Takes only model name.
    Model_Folder[Model] = Model_Name # Overwrites data and only leaves model name.


# Load all N2C2 Folders and just gets their name.
File_Folder = [x[0] for x in os.walk(parent+"/Text_Files")]
for File in File_Folder:
    if "txt" not in File:
        File_Folder.remove(File) # removes any folder contain with "txt"

for File in range(0, len(File_Folder)):
    File_Name = File_Folder[File].split("\\")[-1] # Takes only model name.
    File_Folder[File] = File_Name # Overwrites data and only leaves model name.

    for Model in Model_Folder:
        Annotation_Start = time.time()
        Flair_Model_Annotating_Setup.Annotations(File_Folder[0] , Model)
        Annotation_end =  time.time()
        Annotation_Time = (Annotation_end-Annotation_Start)/60
        print("The following model is complete:" + Model + "\n with it completed on the following dataset:" + File_Folder[0] + "\n and took:" + str(round(Annotation_Time, 2)) + "mins.")
