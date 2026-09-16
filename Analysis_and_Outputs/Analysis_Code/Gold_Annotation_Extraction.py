# -*- coding: utf-8 -*-
"""
Created on 09/04/2026

@author: Lachlan Dalrymple

This script is designed to take Annotated N2C2 files (Gold Std) and extract out the
desired information from each row one at a time: Category, Entity, Start
character and Stop character. The document this came from is also assigned
to enable easy trace back and matching with other documents. Once this is
all gather from every document it is stored in a data frame and saved in a
csv file. 

input: 
    - Directory: This is the location of where the Annotated N2C2
    are located.
    
output:
    - csv file: This file will contain all the required annotations to
    peform the analysis on how well each model performed.
"""

import os
import pandas as pd

parent = "C:/Users/lachl/Master_of_Research/Masters_Research/Model_Results_Outputs"

os.chdir(parent + "/N2C2_2018_ann")

# Extracts all text files that needs to be annotated and adds them to a list
# including the files name so that it can be found later.
Text_Documents_List = []
Document_Name_List = []

for root, dirs, files in os.walk(os.getcwd()):
    for file in files:
        Document_Name_List.append(file) # Add files name to the list.
        with open(os.path.join(root, file), 'r') as f:
            text = f.read() # Extracts the content of the file.
            Text_Documents_List.append(text) # Add this content to the list.

Captured_Results = {
    "Text_Document": [],
    "Category": [],
    "Entity": [],
    "Start Character": [],
    "Stop Character": []}

Captured_Results = pd.DataFrame(Captured_Results)

# Pulls the annotated document out one at a time, so I can extract the
# all the entities required to perform the analysis.
for Document in range(0, len(Text_Documents_List)):
    Current_Text_Document = str(Text_Documents_List[Document])
    Current_Document_Name = Document_Name_List[Document]

    All_Entities = [] # List to store all entities out of Annotation document
    Split_Document = Current_Text_Document.split("\n") # Gets each row individually.
    
    for Split in range(0, len(Split_Document)):
        if Split_Document[Split].startswith("T"): # Select only Term rows.
            All_Entities.append(Split_Document[Split])
            
    for Row in range(0, len(All_Entities)):
        Entity = All_Entities[Row].split("\t") # Breaks out the tab seperated parts.
        Cat_Start_Stop = Entity[1].split(" ") # Breaks out the space seperated parts.
        
        if ";" in Cat_Start_Stop[2]: # Some elements have ; present in them
        # with this being used to denoted something not sure but sure why.
            Entry = {
                "Text_Document": [Current_Document_Name],
                "Category": [Cat_Start_Stop[0]],
                "Entity": [Entity[2]],
                "Start Character": [Cat_Start_Stop[1]],
                "Stop Character": [Cat_Start_Stop[3]]}
        
        else:
            Entry = {
                "Text_Document": [Current_Document_Name],
                "Category": [Cat_Start_Stop[0]],
                "Entity": [Entity[2]],
                "Start Character": [Cat_Start_Stop[1]],
                "Stop Character": [Cat_Start_Stop[2]]}
        
        Entry = pd.DataFrame(Entry)
        Captured_Results = pd.concat([Captured_Results, Entry], ignore_index=True)

# Removes none selected categories.
Categories = ["Drug", "Reason", "Route",
              "Strength", "Frequency", "Dosage",
              "Form"]

Captured_Results = Captured_Results[Captured_Results["Category"].isin(Categories)]

# Saves Results
os.chdir(parent)
Captured_Results.to_csv("N2C2_2018_Annotated_Results.csv", index=False)
