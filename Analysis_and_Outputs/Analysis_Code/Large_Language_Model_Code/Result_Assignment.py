# -*- coding: utf-8 -*-
"""
Created on 12/05/2026

@author: Lachlan Dalrymple

.................................................. 
This script is makes a dataframe containing all the information
regarding the TP, FP and FN for every response.

input: 
    - Directory: Path where the results for used in this analysis are
    stored.
    
output:
    - Csv file:  The results are a dataframe containing the following column
    titles: Run, Document, Category, TP, FP, FN.
"""

# Required packages.
import os
import pandas as pd

Parent_Directory = os.getcwd()
Parent_Directory = Parent_Directory.rsplit("\\", 3)[0]
Work_Directory = Parent_Directory + r"\Model_Results_Outputs"

# Changes to directory containing Gold standard and pulls the CSV for analysis.
os.chdir(Work_Directory)
Gold_Standard = pd.read_csv('N2C2_2018_Annotated_Results.csv')
Gold_Standard = Gold_Standard.sort_values(by=["Text_Document", "Start Character"])
Gold_Standard['Category'] = Gold_Standard['Category'].astype(str).str.lower()

# Gets all unique documents
unique_docs = Gold_Standard["Text_Document"].unique()
for i in range(len(unique_docs)):
    unique_docs[i] = unique_docs[i].split(".")[0]

# Gets all unique categories and makes them in lower case.
unique_category = Gold_Standard["Category"].unique()
for i in range(len(unique_category)):
    unique_category[i] = unique_category[i].lower()

# Gets previously assigned TP and FP.
os.chdir(Work_Directory + r"\All_Outputs\AI_Outputs\Results")
path = os.getcwd()
for roots,dirs,files in os.walk(path):
    for file in files:
        os.chdir(path)
        Annotated_Results = pd.read_csv(file)
        
        # This is for Phi files with nothign matching.
        if Annotated_Results.empty:
            Run = file # If file is empty use the file name
            
        else: 
            Run = Annotated_Results["Run"].unique()[0]

        total_Detections = pd.DataFrame()
        dfs = []
        for document in unique_docs:
            Gold_Document = Gold_Standard[Gold_Standard["Text_Document"].str.contains(document)]
            Current_Document = Annotated_Results[Annotated_Results["Text_Document"].str.contains(document)]

            for category in unique_category:
                # Gets each category so I can take the length difference between the two to work out false positives.
                Current_Category = Current_Document[Current_Document["Category"].str.contains(category)]
                Gold_Category = Gold_Document[Gold_Document["Category"].str.contains(category)]

                # True Positive
                TP = len(Current_Category[Current_Category["Match Type"] == "True Positive"])
                True_Match = TP - len(Gold_Category)

                # False Positive
                FP = len(Current_Category[Current_Category["Match Type"] == "False Positive"])

                False_Negative = len(Gold_Category) - len(Current_Category)
                if False_Negative > 0:
                    data = {
                        "Run": [Run],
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
                        "Run": [Run],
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
        os.chdir(Work_Directory + r"\All_Outputs\AI_Outputs\Matrix_Results")
        name = file.rsplit('_', 1)[0] + "_Matrix.csv"
        dfs[0].to_csv(name, index=False)
