# -*- coding: utf-8 -*-
"""
Created on Thu May 14 12:09:29 2026

@author: lachl
"""

# Required packages.
import os
import pandas as pd

Parent_Directory = os.getcwd()
Parent_Directory = Parent_Directory.rsplit("\\", 3)[0]
Work_Directory = Parent_Directory + r"\Analysis_and_Outputs\Outputs\Large_Language_Models\Matrix_Results"
os.chdir(Work_Directory)
dfs = []

for roots,dirs,files in os.walk(Work_Directory):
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
            Recall = round(TP/(TP+FN) * 100, 2)
            Precision = round(TP/(TP+FP) * 100, 2)
            F1_Score = round(2*(Precision*Recall)/(Precision+Recall), 2)
        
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
                Recall = round(TP/(TP+FN) * 100, 2)
                Precision = round(TP/(TP+FP) * 100, 2)
                
            if Recall == 0 and Precision == 0:
                F1_Score = 0
            else:
                F1_Score = round(2*(Precision*Recall)/(Precision+Recall), 2)
            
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

os.chdir(Parent_Directory + r"\Analysis_and_Outputs\Outputs\Large_Language_Models\Individual_Complete_Results")
for file in range(0, len(files)):
    name = files[file].rsplit('_', 1)[0] + "_Average.csv"
    dfs[file].to_csv(name, index=False)