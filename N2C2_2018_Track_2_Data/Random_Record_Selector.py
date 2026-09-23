# -*- coding: utf-8 -*-
"""
@author: Lachlan Dalrymple

This script looks at all the files and select's 76 record's at random to perform the analysis on.

It stores these result's in a csv which can be used to get the actual files out.
"""

import random, os
import pandas as pd

#Getting Parent directory which will be used as point to move from
Parent_Directory = os.getcwd()

# Changes to directory which will be used for selection.
os.chdir("2018_Track_2_Raw_Medical_Discharge_Summaries")

# Extract all document's within the folder.
Document_Name_List = [] # Makes a list containing all the file names.
for root, dirs, files in os.walk(os.getcwd()):
    for file in files:
        Document_Name_List.append(file) # Add them to the files_list list.

# Randomly sample's 76 files and convert's list to dataframe
Sampled_Records = random.sample(Document_Name_List, 76)
Sampled_Records = pd.DataFrame(Sampled_Records, columns=["Selected Medical Discharge Summariess"])

# Remove's file extension.
Sampled_Records['Selected Medical Discharge Summaries'] = Sampled_Records['Selected Medical Discharge Summaries'].str.replace(r'\.[^.]+$', '', regex=True)

os.chdir("..")
# Save to CSV without the row index numbers
Sampled_Records.to_csv("Randomly_Selected_Medical_Dicharge_Summaries.csv", index=False)

