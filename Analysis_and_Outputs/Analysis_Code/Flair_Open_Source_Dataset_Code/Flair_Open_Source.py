# -*- coding: utf-8 -*-
"""
Created on 07/07/2026

@author: Lachlan Dalrymple

This script is designed to correct the label's within the inital csv document's
to the labels that will be used in my project so that they can be matched at in
a later script.
"""

# Loads all required packages.
import os
import pandas as pd

# Changes to correct working directory.
Parent_Directory = os.getcwd()
Work_Directory = Parent_Directory.rsplit("\\", 2)[0]
os.chdir(Work_Directory + r"\All_Outputs\Flair_Open_Source")

# File for tag correction
Correction = pd.read_excel('Label_Correction.xlsx')
Removal_List = pd.read_excel('Label_Removal.xlsx')

# Load all records from Flair open source models.
work_list = []
work_path = [x[0] for x in os.walk(Work_Directory)]
for path in work_path:
    if r"Flair_Open_Source\Uncorrected_Label_Run" in path:
        if path.endswith("Label_Run"):
            continue
        else:
            work_list.append(path)
del work_path

# Loads all csv for each run
for path in work_list:
    os.chdir(path)
    
    Doc_List = []
    Doc_Name = []
    for root, dirs, files in os.walk(os.getcwd()):
        for file in files:
            os.chdir(root) # Makes sure directory is correct before loading documents
            file_name = file.rsplit("_", 4)[0]
            Doc_Name.append(file_name)
            
            Document = pd.read_csv(file)
            Document = Document.drop(columns=['Unnamed: 0'])
            Doc_List.append(Document)

            # Correct the tags in the document
            for index, Document in enumerate(Doc_List):
                for row in Document.itertuples():
                    for Correct_Tag in Correction.itertuples():
                        if row[4] == Correct_Tag[1]: # Finds if the tags matches.
                            Document.at[row[0], 'Tag'] = Correct_Tag[2] # Corrects the tag
                            # to the tag I want to use.
            
                # Remove tag's we don't require
                Doc_List[index] = Document[~Document['Tag'].isin(Removal_List["Tag"])]
            
            # Sets save location
            Run_Location = root.rsplit("\\", 1)[1]
            os.chdir(Work_Directory + r"\All_Outputs\Flair_Open_Source\Corrected_Label_Run\\" + Run_Location)
            
            # Saves files with correct name.
            for i, Document in enumerate(Doc_List):
                Document.to_csv(Doc_Name[i] + '.csv', index=False)