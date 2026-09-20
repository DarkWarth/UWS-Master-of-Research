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
os.chdir(Work_Directory + r"\Outputs\Flair_Open_Source_Dataset_Models\Individual_Complete_Results")

dfs = []

for root, dirs, files in os.walk(os.getcwd()):
    for file in files:
        Matrix = pd.DataFrame()
        Matrix_Results = pd.read_csv(file)
        unique_category = Matrix_Results["Category"].unique()
        
        # Each Run
        TP = sum(Matrix_Results["True Positive"])
        FP = sum(Matrix_Results["False Positive"])
        FN = sum(Matrix_Results["False Negative"])
        
        if TP == 0:
            Recall = 0
            Precision = 0
            F1_Score = 0
        else:
            Recall = TP/(TP+FN) * 100
            Precision = TP/(TP+FP) * 100
            F1_Score = 2*(Precision*Recall)/(Precision+Recall)
        
        data = {
            "Run": [file],
            "Category": ["All"],
            "Recall": [Recall],
            "Precision": [Precision],
            "F1_Score": [F1_Score],
            }
        data = pd.DataFrame(data)
        Matrix = pd.concat([Matrix, data])
        
        # Each category
        for category in unique_category:
            Matrix_Category = Matrix_Results[Matrix_Results["Category"] == category]
            
            TP = sum(Matrix_Category["True Positive"])
            FP = sum(Matrix_Category["False Positive"])
            FN = sum(Matrix_Category["False Negative"])
            
            # Checks for if TP is 0 otherwise calculation can't be performed.
            if TP == 0:
                Recall = 0
                Precision = 0
                F1_Score = 0
            else: 
                Recall = TP/(TP+FN) * 100
                Precision = TP/(TP+FP) *100
                
            if Recall == 0 and Precision == 0:
                F1_Score = 0
            else:
                F1_Score = 2*(Precision*Recall)/(Precision+Recall)
            
            data = {
                "Run": [file],
                "Category": [category],
                "Recall": [Recall],
                "Precision": [Precision],
                "F1_Score": [F1_Score],
                }
            data = pd.DataFrame(data)
            Matrix = pd.concat([Matrix, data])
            
        dfs.append(Matrix)
        
os.chdir(Work_Directory + r"\Outputs\Flair_Open_Source_Dataset_Models\Individual_Complete_Results")
for file in range(0, len(files)):
    name = files[file].rsplit('_', 1)[0] + "_Average.csv"
    dfs[file].to_csv(name, index=False)