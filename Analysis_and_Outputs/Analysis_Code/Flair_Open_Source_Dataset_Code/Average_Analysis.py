# -*- coding: utf-8 -*-
"""
Created on 22/07/2026

@author: Lachlan Dalrymple
"""

import os
import pandas as pd

Parent_Directory = os.getcwd()
Parent_Directory = Parent_Directory.rsplit("\\", 3)[0]
Work_Directory = Parent_Directory + r"\Model_Results_Outputs\All_Outputs\Flair_Open_Source\Complete_Results"

# Changes to directory containing results in matrix format and pulls the CSV for analysis.
os.chdir(Work_Directory)
dfs = []
Average_Results = []
unique_docs = []

# Gets Complete results to get average.
for roots,dirs,files in os.walk(Work_Directory):
    for file in files:
        dfs.append(file)

# Gets unique doc so can do average.
for file in dfs:
    unique_docs.append(file.rsplit("_", 3)[0])
unique_docs = list(set(unique_docs))

for docs in unique_docs:
    Result_List = []
    Matrix = pd.DataFrame()
    for file in dfs:
        if file.startswith(docs):
            Result_List.append(pd.read_csv(file))
    
    unique_category = Result_List[0]["Category"].unique()
    for Category in unique_category:
        Recall = 0
        Precision = 0
        F1_Score = 0
        for file in Result_List:
            Result = file[file["Category"] == Category]
            Recall = Recall + sum(Result["Recall"])
            Precision = Precision + sum(Result["Precision"])
            F1_Score = F1_Score + sum(Result["F1_Score"])

        Recall = Recall/len(Result_List)
        Precision = Precision/len(Result_List)
        F1_Score = F1_Score/len(Result_List)
            
        data = {
            "Run": [docs],
            "Category": [Category],
            "Recall": [Recall],
            "Precision": [Precision],
            "F1_Score": [F1_Score],
            }
        data = pd.DataFrame(data)
        Matrix = pd.concat([Matrix, data])
    
    Average_Results.append(Matrix)

os.chdir(Parent_Directory + r"\Model_Results_Outputs\All_Outputs\Flair_Open_Source\Complete_Average_Results")
for file in range(0, len(unique_docs)):
    Average_Results[file].to_csv(unique_docs[file]+".csv", index=False)