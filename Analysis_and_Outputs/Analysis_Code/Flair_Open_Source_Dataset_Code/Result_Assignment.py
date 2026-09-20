# -*- coding: utf-8 -*-
"""
Created on 09/07/2026

@author: Lachlan Dalrymple
"""

import os
import pandas as pd

# Changes to correct working directory.
Parent_Directory = os.getcwd()
Work_Directory = Parent_Directory.rsplit("\\", 2)[0]
os.chdir(Work_Directory)

# Loads Gold standard Annotations.
Gold_Standard = pd.read_csv("N2C2_2018_Annotated_Results.csv")
Gold_Standard.rename(columns={'Start Character': 'Start',
                   'Category': 'Tag', 'Entity': 'Text'}
                     , inplace=True)
Gold_Standard.loc[:, "Tag"] = Gold_Standard["Tag"].astype(str).str.lower()

# Gets all unique documents
unique_docs = Gold_Standard["Text_Document"].unique()
for i in range(len(unique_docs)):
    unique_docs[i] = unique_docs[i].split(".")[0]

# Gets all unique categories and makes them in lower case.
unique_category = Gold_Standard["Tag"].unique()

for i in range(len(unique_category)):
    unique_category[i] = unique_category[i].lower()

# Load all records from Flair open source models.
work_list = []
work_path = [x[0] for x in os.walk(Work_Directory + r"\Outputs\Flair_Open_Source_Dataset_Models\Match_Assigned_Results")]
for path in work_path:
    if path.endswith("Results"):
        continue
    else:
        work_list.append(path)
        
# Loads all csv for each run
for path in work_list:
    os.chdir(path)
    Document_List = []
    Document_Name = []
    
    for root, dirs, files in os.walk(os.getcwd()):
        for file in files:
            os.chdir(root) # Makes sure directory is correct before loading documents
            Document = pd.read_csv(file)
            Document_Name.append(file)
            Document_List.append(Document)
            
            file = file.rsplit(".", 1)[0]
            file = file.rsplit("_", 1)[0]
            Run = root.rsplit("\\", 1)[1]
            Runs = file + "_" + Run

            for Document in Document_List:
                dfs = []
                total_Detections = pd.DataFrame()
                for document in unique_docs:
                    Gold_Document = Gold_Standard[Gold_Standard["Text_Document"].str.contains(document)]
                    Current_Document = Document[Document["Source"].str.contains(document)]

                    for category in unique_category:
                        # Gets each category so I can take the length difference between the two to work out false positives.
                        Current_Category = Current_Document[Current_Document["Tag"] == category]
                        Gold_Category = Gold_Document[Gold_Document["Tag"] == category]

                        # True Positive
                        TP = len(Current_Category[Current_Category["Match Type"] == "True Positive"])
                        True_Match = TP - len(Gold_Category)

                        # False Positive
                        FP = len(Current_Category[Current_Category["Match Type"] == "False Positive"])

                        False_Negative = len(Gold_Category) - len(Current_Category)
                        if False_Negative > 0:
                            data = {
                                "Run": [Runs],
                                "Document": [document],
                                "Category": [category],
                                "True Positive": [TP],
                                "False Positive": [FP],
                                "False Negative": [False_Negative],
                                }
                            data = pd.DataFrame(data)
                            total_Detections = pd.concat([total_Detections, data])
                    
                        else:
                            data = {
                                "Run": [Runs],
                                "Document": [document],
                                "Category": [category],
                                "True Positive": [TP],
                                "False Positive": [FP],
                                "False Negative": [0],
                                }
                            data = pd.DataFrame(data)
                            total_Detections = pd.concat([total_Detections, data])
                        
                dfs.append(total_Detections)

                # Change location to save results.
                os.chdir(Work_Directory + r"\Outputs\Flair_Open_Source_Dataset_Models\Individual_Complete_Results")
                name = Runs + "_Matrix.csv"
                dfs[0].to_csv(name, index=False)