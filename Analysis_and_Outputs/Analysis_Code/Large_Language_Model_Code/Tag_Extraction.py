# -*- coding: utf-8 -*-
"""
Created on 01/04/2026

@author: Lachlan Dalrymple

This script takes a directory containing the outputs from a model and goes
through each document to extract the xml tags and assign them into a data 
frame which contains the following information: Document name, Category,
Entity, Start character and Stop Character. With this being saved and used
for analysis.

input: 
    - Directory: This is the location of where the Model annotated N2C2
    are located.
    
output:
    - csv file: This file will contain all the required annotations to
    peform the analysis for each model.
"""

import os
import pandas as pd

# Switches to this location and get all result files.
Parent_Directory = os.getcwd()
Parent_Directory = Parent_Directory.rsplit("\\", 3)[0]
Work_Directory = Parent_Directory + r"\Annotation\Large_Language_Model_Annotation"

parent_path = [x[0] for x in os.walk(Work_Directory)]
path_list = []
children_path = []

# Get all paths that end with XML_Extraction so we can get out results.
for path in parent_path:
    if path.endswith("Annotation"):
        path_list.append(path)

# Gets each run from these paths and stores it in a list
for path in path_list:
    child_path = [x[0] for x in os.walk(path)]
    child_path = child_path[1:]
    children_path.append(child_path)

# Loops through each child path and set's it up to extract the entities out
# of the document.
for child_path in children_path:
    for path in child_path:
        os.chdir(path)
        
        # Get's model name and run and stores them for later use.
        File_name = path.rsplit("\\",4)[1]
        Run_Name = path.rsplit("\\",4)[4]

        Text_Documents_List = []
        Document_Name_List = []

        # Loops through ever document in with that run and extracts the entities,
        # category, start and stop character.
        for root, dirs, files in os.walk(os.getcwd()):
            os.chdir(root)
            for file in files:
                Document_Name_List.append(file) # Add files name to the list.
                with open(os.path.join(root, file), 'r', encoding="utf-8") as Current_Document_Name:
                    Text = Current_Document_Name.read() # Extracts the content of the file.
                    Text_Documents_List.append(Text) # Add this content to the list.
            
                    # Creates a blank dataframe to store all results in.
                    Captured_Results = {
                        "Text_Document": [],
                        "Category": [],
                        "Entity": [],
                        "Start Character": [],
                        "Stop Character": []}
                    Captured_Results = pd.DataFrame(Captured_Results)
                
                for Text in range(0, len(Text_Documents_List)):
                    Current_Document_Name = Document_Name_List[Text]
                    Current_Document = Text_Documents_List[Text]

                    # Creates a list to store of xml tags which can be used
                    # to extract the specific entities out.
                    used = []
                    matches = []
                    
                    # List of tag's I'm looking for. I won't use the first one
                    # it is include as to prevent error's.
                    Conditions = ["-<", "<", "</"]
                    Conditions = sorted(Conditions, key=len, reverse=True)
                    for condition in Conditions:
                        start = 0
                        while True:
                            pos = Current_Document.find(condition, start)
                            if pos == -1:
                                break

                            end = pos + len(condition)

                            # Check if this overlaps an existing match
                            overlap = any(pos < u_end and end > u_start for u_start, u_end in used)

                            if not overlap:
                                matches.append((pos, condition))
                                used.append((pos, end))

                            start = pos + 1
                    
                    matches.sort()
                    Document = Current_Document
                    for Matched in matches:
                        Split_Document_Pre_Tag = []
                        Split_Document_Post_Tag = []
                        
                        if Matched[1] == "<":
                            Split_Document_Pre_Tag = Document.split(Matched[1], maxsplit=1)
                            # Skips over < split if their is nothing at the end of this.
                            if len(Split_Document_Pre_Tag) == 1:
                                Document = Split_Document_Pre_Tag[0]
                                continue
                            
                            Split_Document_Post_Tag = Split_Document_Pre_Tag[1].split(">", maxsplit=1)
                                
                            if len(Split_Document_Post_Tag) == 1:
                                Document = Split_Document_Post_Tag[0]
                                continue
                            
                            # Extract Entity, Category, Start Character, and Stop Character
                            # and them the panda's list.
                            else:
                                Category = Split_Document_Post_Tag[0]
                            
                                Entity_Finder = Split_Document_Post_Tag[1].split("<", maxsplit=1)
                                Entity = Entity_Finder[0]
                                Start_Character = len(Split_Document_Pre_Tag[0])
                            
                                Stop_Character = Start_Character + len(Entity)
                                Document = Split_Document_Pre_Tag[0] + Split_Document_Post_Tag[1]
                            
                                Entry = {
                                "Text_Document": [Current_Document_Name],
                                "Category": [Category],
                                "Entity": [Entity],
                                "Start Character": [Start_Character],
                                "Stop Character": [Stop_Character]}

                                Entry = pd.DataFrame(Entry)
                                Captured_Results = pd.concat([Captured_Results, Entry], ignore_index=True)
                        
                        # Remove's end XML tag and patches the document back together.
                        if Matched[1] == "</":
                            Split_Document_Pre_Tag = Document.split(Matched[1], maxsplit=1)
                            # Skips over </ split if their is nothing at the end of this.
                            if len(Split_Document_Pre_Tag) == 1:
                                Document = Split_Document_Pre_Tag[0]
                                
                            else:
                                Split_Document_Post_Tag = Split_Document_Pre_Tag[1].split(">", maxsplit=1)
                                Document = Split_Document_Pre_Tag[0] + Split_Document_Post_Tag[1]

            # Drops duplicate categories.
            Captured_Results = Captured_Results.drop_duplicates()
            print("Following model completed:", File_name, Run_Name)

        # Removes none valid categories.
        Categories = ["drug", "reason", "route",
                      "strength", "frequency", "dosage",
                      "form"]

        Captured_Results = Captured_Results[Captured_Results["Category"].isin(Categories)]

        # Removes none valid responses:
        Responses = ["", " ", "\n  ", "\n", " (not specified) ",
                     "=", "...", "Not specified", "None",
                     "Expired", "unknown", "not given", "n/a",
                     "Date Range", "not specified", "Not Applicable"]

        for invalid in Responses:
            Captured_Results = Captured_Results.replace(invalid, pd.NA).dropna()
        
        # Changes file location and save results their.
        docker_path = File_name.split("_")[0]
        os.chdir(Parent_Directory + r"\Analysis_and_Outputs\Outputs\Large_Language_Models" + docker_path)
        Captured_Results.to_csv("N2C2_2018_" + Run_Name +".csv", index=False)