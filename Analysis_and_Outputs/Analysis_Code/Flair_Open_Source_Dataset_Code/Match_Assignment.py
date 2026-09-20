# -*- coding: utf-8 -*-
"""
Created on 08/07/2026

@author: Lachlan Dalrymple
"""

# Loads all required packages.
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
    if r"Corrected_Label_Run" in path:
        if path.endswith("Label_Run"):
            continue
        else:
            work_list.append(path)
            
Data_Frames = {}

# Gets all the csv results for each model
for path in work_list:
    os.chdir(path)
    for roots,dirs,files in os.walk(path):
        for file in files:
            Data_Frames.update({path.rsplit("\\", 1)[1]+ "_" + str(file): pd.read_csv(file)})

Keys = Data_Frames.keys()
total_Detections = pd.DataFrame()

for Key in Keys:
    Data_Frame = Data_Frames.get(Key)
    Data_Frame = Data_Frame.sort_values(by=["Source", "Start"])
    Data_Frame["Run"] = Key

    # Make all entities lower case and removes any white spaces before or after text.
    Data_Frame.loc[:, "Text"] = Data_Frame['Text'].astype(str).str.strip().str.lower()
    Gold_Standard.loc[:, "Text"] = Gold_Standard['Text'].astype(str).str.strip().str.lower()
            
    # Make all categories lower case.
    Gold_Standard.loc[:, "Tag"] = Gold_Standard['Tag'].astype(str).str.lower()

    # Runs through each document one at a time.
    for doc in unique_docs:
        filtered_result = Data_Frame[Data_Frame["Source"].str.contains(doc)]
        filtered_Gold = Gold_Standard[Gold_Standard["Text_Document"].str.contains(doc)]
        
        # Runs through each category one at a time.
        for category in unique_category:
            filtered_Cat_result = filtered_result[filtered_result["Tag"] == category]
            filtered_Cat_Gold = filtered_Gold[filtered_Gold["Tag"].str.contains(category)]
        
            if len(filtered_result) > 0:
                # Perfect match
                Perfect = ( # Finds perfect match based on entity and start character.
                    filtered_Cat_result["Text"].isin(filtered_Cat_Gold["Text"]) &
                    filtered_Cat_result["Start"].isin(filtered_Cat_Gold["Start"])
                    )
                
                Perfect_result = filtered_Cat_result[Perfect]
                Perfect_result["Match Type"] = "True Positive"
                total_Detections = pd.concat([total_Detections, Perfect_result])
                
                # Almost Perfect(start_character) :this filter characters that perfectly matched but were slightly off for start character position.
                # Could be a number of reasons for this.
                Almost_Perfect = filtered_Cat_result.merge(filtered_Cat_Gold, on=['Text', 'Tag'],
                                                       how='inner')
                Almost_Perfect['abs_diff'] = (Almost_Perfect['Start_x']
                                              - Almost_Perfect['Start_y']).abs()
                Almost_Perfect = Almost_Perfect[(Almost_Perfect['abs_diff'] < 50)
                                                & (Almost_Perfect['abs_diff'] != 0)]
                
                # This only get one entry, if multiple are matching.
                Almost_Perfect = filtered_Cat_result[filtered_Cat_result['Start'].isin(Almost_Perfect['Start_x'])]
                Almost_Perfect["Match Type"] = "True Positive"
                mask = ( # Finds perfect match based on entity and start character.
                    Almost_Perfect["Text"].isin(total_Detections["Text"]) &
                    Almost_Perfect["Start"].isin(total_Detections["Start"])
                    )
                Almost_Perfect = Almost_Perfect[~mask]
                
                total_Detections = pd.concat([total_Detections, Almost_Perfect])

    # Filtering Results to get false positive
    cols = ['Tag', "Text", "Start"]  # columns to match on

    matching_cols = Data_Frame.merge(total_Detections[cols], on=cols, how='left', indicator=True)

    # Find rows that dont match what already marked as TP.
    False_Positive = matching_cols[matching_cols['_merge'] == 'left_only'].drop(columns='_merge')
    False_Positive["Match Type"] = "False Positive"
    total_Detections = pd.concat([total_Detections, False_Positive])

# Change location to save results.
os.chdir(Work_Directory + r"\Outputs\Flair_Open_Source_Dataset_Models\Match_Assigned_Results")
for Key in Keys:
    Run = total_Detections[total_Detections["Run"] == Key]
    Run.to_csv(Key.rsplit(".", 1)[0] + "_Results.csv", index=False)