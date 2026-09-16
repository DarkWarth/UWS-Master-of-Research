# -*- coding: utf-8 -*-

"""
Created on 22/04/2026

@author: Lachlan Dalrymple

This script is desire the wether results of what each model determined
are correct, and how correct they are. It will also determine what
results are incorrect and what results were missed.

input: 
    - Directory: Path where the results for used in this analysis are
    stored.
    
output:
    - Csv file:  It stores all analysised results in a single csv file.
"""

# Required packages.
import os
import pandas as pd

Parent_Directory = os.getcwd()
Parent_Directory = Parent_Directory.rsplit("\\", 3)[0]
Working_Directory = Parent_Directory + r"\Model_Results_Outputs"

# Changes to directory containing Gold standard and pulls the CSV for analysis.
os.chdir(Working_Directory)
Gold_Standard = pd.read_csv("N2C2_2018_Annotated_Results.csv")
Gold_Standard = Gold_Standard.sort_values(by=["Text_Document", "Start Character"])

# Gets all unique documents
unique_docs = Gold_Standard["Text_Document"].unique()
for i in range(len(unique_docs)):
    unique_docs[i] = unique_docs[i].split(".")[0]

# Gets all unique categories and makes them in lower case.
unique_category = Gold_Standard["Category"].unique()
for i in range(len(unique_category)):
    unique_category[i] = unique_category[i].lower()

# Walks through all the directories to get path for model results.
parent_path = [x[0] for x in os.walk(Working_Directory)]
path_list = []
Data_Frames = {}

# Get all paths that end with Output so we can get out results.
for path in parent_path:
    if r"All_Outputs\AI_Outputs" in path:
        if path.endswith("Results"):
            continue
        if path.endswith("AI_Outputs"):
            continue
        else:
            path_list.append(path)

# Gets all the csv results for each model
for path in path_list:
    os.chdir(path)
    for roots,dirs,files in os.walk(path):
        for file in files:
            Data_Frames.update({path.rsplit("\\", 1)[1]+ "_" + str(file): pd.read_csv(file)})

Keys = Data_Frames.keys()
total_Detections = pd.DataFrame()

for Key in Keys:
    Data_Frame = Data_Frames.get(Key)
    Data_Frame = Data_Frame.sort_values(by=["Text_Document", "Start Character"])
    Data_Frame["Run"] = Key

    # Make all entities lower case and removes any white spaces before or after text.
    Data_Frame.loc[:, "Entity"] = Data_Frame['Entity'].astype(str).str.strip().str.lower()
    Gold_Standard.loc[:, "Entity"] = Gold_Standard['Entity'].astype(str).str.strip().str.lower()
            
    # Make all categories lower case.
    Gold_Standard.loc[:, "Category"] = Gold_Standard['Category'].astype(str).str.lower()

    # Runs through each document one at a time.
    for doc in unique_docs:
        filtered_result = Data_Frame[Data_Frame["Text_Document"].str.contains(doc)]
        filtered_Gold = Gold_Standard[Gold_Standard["Text_Document"].str.contains(doc)]
        
        # Runs through each category one at a time.
        for category in unique_category:
            filtered_Cat_result = filtered_result[filtered_result["Category"] == category]
            filtered_Cat_Gold = filtered_Gold[filtered_Gold["Category"].str.contains(category)]
        
            if len(filtered_result) > 0:
                # Perfect match
                Perfect = ( # Finds perfect match based on entity and start character.
                    filtered_Cat_result["Entity"].isin(filtered_Cat_Gold["Entity"]) &
                    filtered_Cat_result["Start Character"].isin(filtered_Cat_Gold["Start Character"])
                    )
                
                Perfect_result = filtered_Cat_result[Perfect]
                Perfect_result["Match Type"] = "True Positive"
                total_Detections = pd.concat([total_Detections, Perfect_result])
                
                # Almost Perfect(start_character) :this filter characters that perfectly matched but were slightly off for start character position.
                # Could be a number of reasons for this.
                Almost_Perfect = filtered_Cat_result.merge(filtered_Cat_Gold, on=['Entity', 'Category'],
                                                       how='inner')
                Almost_Perfect['abs_diff'] = (Almost_Perfect['Start Character_x']
                                              - Almost_Perfect['Start Character_y']).abs()
                Almost_Perfect = Almost_Perfect[(Almost_Perfect['abs_diff'] < 50)
                                                & (Almost_Perfect['abs_diff'] != 0)]
                
                # This only get one entry, if multiple are matching.
                Almost_Perfect = filtered_Cat_result[filtered_Cat_result['Start Character'].isin(Almost_Perfect['Start Character_x'])]
                Almost_Perfect["Match Type"] = "True Positive"
                mask = ( # Finds perfect match based on entity and start character.
                    Almost_Perfect["Entity"].isin(total_Detections["Entity"]) &
                    Almost_Perfect["Start Character"].isin(total_Detections["Start Character"])
                    )
                Almost_Perfect = Almost_Perfect[~mask]
                
                total_Detections = pd.concat([total_Detections, Almost_Perfect])

    # Filtering Results to get false positive
    cols = ['Category', "Entity", "Start Character"]  # columns to match on

    matching_cols = Data_Frame.merge(total_Detections[cols], on=cols, how='left', indicator=True)

    # Find rows that dont match what already marked as TP.
    False_Positive = matching_cols[matching_cols['_merge'] == 'left_only'].drop(columns='_merge')
    False_Positive["Match Type"] = "False Positive"
    total_Detections = pd.concat([total_Detections, False_Positive])
  
# Change location to save results.
os.chdir(Working_Directory + r"\All_Outputs\AI_Outputs\Results")
for Key in Keys:
    Run = total_Detections[total_Detections["Run"] == Key]
    Run.to_csv(Key.rsplit(".", 1)[0] + "_Results.csv", index=False)
