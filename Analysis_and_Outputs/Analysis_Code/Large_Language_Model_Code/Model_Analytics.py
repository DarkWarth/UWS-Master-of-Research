# -*- coding: utf-8 -*-
"""
Created on Wed Aug 19 09:44:12 2026

@author: lachl
"""

import os
import pandas as pd
import numpy as np

Parent_Directory = os.getcwd()
Parent_Directory = Parent_Directory.rsplit("\\", 3)[0]
Work_Directory = Parent_Directory + r"\Model_Results_Outputs\All_Outputs\AI_Outputs\Complete_Results"

# Changes to directory containing results in matrix format and pulls the CSV for analysis.
os.chdir(Work_Directory)
dfs = []
Average_Results = pd.DataFrame()
unique_docs = []

# Gets Complete results to get average.
for roots,dirs,files in os.walk(Work_Directory):
    for file in files:
        dfs.append(file)

# Gets unique doc so can do average.
for file in dfs:
    unique_docs.append(file.split("_", 1)[0])

unique_docs = list(set(unique_docs))

stats_list_name = ["Recall", "Precision", "F1 Score"]

for docs in unique_docs:
    average_list = []
    Matrix = pd.DataFrame()
    for file in dfs:
        if file.startswith(docs):
            average_list.append(pd.read_csv(file))
            print(docs)
            
        Average_Stats = pd.DataFrame()
    
    unique_category = average_list[0]["Category"].unique()

    for Category in unique_category:
        Recall = 0
        Precision = 0
        F1_Score = 0
        Result_Set = pd.DataFrame()
        for file in average_list:
            Result = file[file["Category"] == Category]
            Result_Set = pd.concat([Result_Set, Result], ignore_index=True)
            
        Recall_Mean = np.mean(Result_Set["Recall"])
        Recall_STD = np.std(Result_Set["Recall"])
        Recall_RSD = (Recall_STD/Recall_Mean)*100
            
        Precision_Mean = np.mean(Result_Set["Precision"])
        Precision_STD = np.std(Result_Set["Precision"])
        Precision_RSD = (Precision_STD/Precision_Mean)*100
            
        F1_Score_Mean = np.mean(Result_Set["F1_Score"])
        F1_Score_STD = np.std(Result_Set["F1_Score"])
        F1_Score_RSD = (Recall_STD/Recall_Mean)*100
        
        stats_list = [Recall_Mean, Recall_STD, Recall_RSD,
                      Precision_Mean, Precision_STD, Precision_RSD,
                      F1_Score_Mean, F1_Score_STD, F1_Score_RSD]
        
        for i in range(0,3):
            Average_Stats = pd.DataFrame({'Run': [file["Run"][0].split("_")[0]], 'Category': [Category],
            "Evaluation Type": [stats_list_name[i]], "Mean":[stats_list[(3*i)]],
            "Standard Deviation": [stats_list[(3*i)+1]],
            "Relative Standard Deviation": [stats_list[(3*i)+2]]})
            
            Average_Results = pd.concat([Average_Results, Average_Stats], ignore_index=True)

os.chdir("..")
os.chdir("Result_Analytics")
for docs in unique_docs:
    Result = Average_Results[Average_Results['Run'] == docs]
    Result.to_csv(docs + "_Analytics.csv", index=False)
