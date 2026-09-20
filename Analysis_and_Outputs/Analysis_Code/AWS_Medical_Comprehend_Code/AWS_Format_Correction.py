# -*- coding: utf-8 -*-
"""
Created on 29/07/2026

@author: Lachlan Dalrymple
"""

# Required packages
import json, os

# Changing to working directory and set global parent directory
os.chdir("../../")
Parent_Directory = os.getcwd()
Work_Directory = Parent_Directory + r"\Outputs\AWS_Medical_Comprehend\Raw_Selected_Annotations"
os.chdir(Work_Directory)

# Load all records from AWS Medical Comphrend.
work_list = []
for root, dirs, files in os.walk(os.getcwd()):
    for file in files:
        with open(file, "r", encoding="utf-8") as f:
            Record = json.load(f)
            work_list.append(Record)

# Collapse the Entities list and the UnmappedAttributes into a single list:
for Record in work_list:
    if "UnmappedAttributes" in Record:
        for Attribute in Record["UnmappedAttributes"]:
            Record["Entities"].append(Attribute)
        del Record["UnmappedAttributes"]
    else:
        continue

# Collapse the Entities list and the UnmappedAttributes into a single list:
for Record in work_list:
    for Result in Record["Entities"]:
        if "Attributes" in Result:
            Record["Entities"].append(Result["Attributes"][0])
        else:
            continue

# List of labels to keep.
Annotation_List = ["FREQUENCY", "DURATION",
                   "ROUTE_OR_MODE", "DOSAGE", "FORM",
                   "STRENGTH", "RATE", "DX_NAME", "BRAND_NAME",
                   "GENERIC_NAME"]

# Filters unnecessary labels and duplicate labels
# from results.
Annotations_List = []
for index, Record in enumerate(work_list):
    Result_Entities = Record["Entities"]
    Annotations = []
    for index, result in enumerate(Result_Entities):
        # Gets categories which match the N2C2 reference.
        if "Type" in result:
            if result["Type"] in Annotation_List:   
                Annotations.append(index)
        
        # Gets categories which match the N2C2 reference.
        if "tag" in result:
            if result["tag"] in Annotation_List:   
                Annotations.append(index)
                
    Annotations_List.append(Annotations)

Select_Work_List = []
for Record, Annotations in zip(work_list, Annotations_List):
    Result_Entities = Record["Entities"]
    Selected_Annotations = [Result_Entities[i] for i in Annotations]
    Select_Work_List.append(Selected_Annotations)

Work_Directory = Parent_Directory + r"\Outputs\AWS_Medical_Comprehend\Raw_Selected_Annotations"
os.chdir(Work_Directory)

# Saves each record individually.
for Record, Selected_Annotations in zip(files, Select_Work_List):
    with open(Record, "w", encoding="utf-8") as f:
        json.dump(Selected_Annotations, f, indent=2, ensure_ascii=False)