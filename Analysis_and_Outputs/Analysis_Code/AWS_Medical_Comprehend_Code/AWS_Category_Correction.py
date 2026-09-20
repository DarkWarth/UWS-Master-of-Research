# -*- coding: utf-8 -*-
"""
Created on Thu Jul 30 11:43:47 2026

@author: lachl
"""

# Required packages
import json, os
import pandas as pd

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

# Chnages the dictonary file structure to dataframe and keeping only what I need.
Result = pd.DataFrame()
for Record, file in zip(work_list, files):
    for record in Record:
        if "Type" and "BeginOffset" in record:
            data = {
                "Text Document": file,
                "Category": record["Type"],
                "Entity": record["Text"],
                "Start Character": record["BeginOffset"],
                "End Character": record["EndOffset"]
                }

        if "tag" and "start_offset" in record:
            data = {
                "Text Document": file,
                "Category": record["tag"],
                "Entity": record["text"],
                "Start Character": record["start_offset"],
                "End Character": record["end_offset"]
                }

        data = pd.DataFrame([data])
        Result = pd.concat([Result, data], ignore_index=True)
        Result = Result.sort_values("Start Character", ascending=True)

# Renaming categories to match N2C2 standard.
Result["Category"] = Result["Category"].replace({"STRENGTH": "strength"})
Result["Category"] = Result["Category"].replace({"RATE": "strength"})
Result["Category"] = Result["Category"].replace({"ROUTE_OR_MODE": "route"})
Result["Category"] = Result["Category"].replace({"GENERIC_NAME": "drug"})
Result["Category"] = Result["Category"].replace({"FREQUENCY": "frequency"})
Result["Category"] = Result["Category"].replace({"FORM": "form"})
Result["Category"] = Result["Category"].replace({"DX_NAME": "reason"})
Result["Category"] = Result["Category"].replace({"DURATION": "frequency"})
Result["Category"] = Result["Category"].replace({"DOSAGE": "dosage"})
Result["Category"] = Result["Category"].replace({"BRAND_NAME": "drug"})

# CHanges location and saves the file.
os.chdir(Parent_Directory + r"\Outputs\AWS_Medical_Comprehend\Formatted_Annotations")
name = "AWS_Corrected_Format.csv"
Result.to_csv(name, index=False)
