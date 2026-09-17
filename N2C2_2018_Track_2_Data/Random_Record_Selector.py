# -*- coding: utf-8 -*-
"""
Created on Wed Sep 16 11:35:32 2026

@author: lachl
"""

import random, os
import pandas as pd

#Getting Parent directory which will be used as point to move from
Parent_Directory = os.getcwd()

# Changes to directory which will be used for selection.
os.chdir("2018_Track_2_Raw_Medical_Discharge_Summaires")

# Extract all document's within the folder.
Document_Name_List = [] # Makes a list containing all the file names.
for root, dirs, files in os.walk(os.getcwd()):
    for file in files:
        Document_Name_List.append(file) # Add them to the files_list list.

# Randomly sample's 76 files and convert's list to dataframe
Sampled_Records = random.sample(Document_Name_List, 76)
Sampled_Records = pd.DataFrame(Sampled_Records, columns=["Selected Medical Discharge summaires"])

# Remove's file extension.
Sampled_Records['Selected Medical Discharge summaires'] = Sampled_Records['Selected Medical Discharge summaires'].str.replace(r'\.[^.]+$', '', regex=True)

os.chdir("..")
# Save to CSV without the row index numbers
Sampled_Records.to_csv("Randomly_Selected_Medical_Dicharge_Summaries.csv", index=False)

