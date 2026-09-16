# -*- coding: utf-8 -*-
"""
Created on Sun May 17 16:36:32 2026

@author: lachl
"""

import os
import pandas as pd

Parent_Directory = os.getcwd()
Parent_Directory = Parent_Directory.rsplit("\\", 3)[0]
Work_Directory = Parent_Directory + r"\Model_Results_Outputs\All_Outputs\AI_Outputs\Complete_Results"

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
    unique_docs.append(file.split("_", 1)[0])

unique_docs = list(set(unique_docs))

for docs in unique_docs:
    average_list = []
    Matrix = pd.DataFrame()
    for file in dfs:
        if file.startswith(docs):
            average_list.append(pd.read_csv(file))
    
    unique_category = average_list[0]["Category"].unique()
    for Category in unique_category:
        Recall = 0
        Precision = 0
        F1_Score = 0
        for file in average_list:
            Result = file[file["Category"] == Category]
            Recall = Recall + sum(Result["Recall"])
            Precision = Precision + sum(Result["Precision"])
            F1_Score = F1_Score + sum(Result["F1_Score"])
            
            if file["Run"][0].endswith("Run_5_Matrix.csv"):
                Recall = Recall/len(average_list)
                Precision = Precision/len(average_list)
                F1_Score = F1_Score/len(average_list)
            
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
        
os.chdir("..")
os.chdir("Complete_Average_Results")
for file in range(0, len(unique_docs)):
    Average_Results[file].to_csv(unique_docs[file]+".csv", index=False)
