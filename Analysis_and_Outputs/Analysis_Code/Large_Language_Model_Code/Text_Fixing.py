# -*- coding: utf-8 -*-
"""
Created on 04/03/2026

@author: Lachlan Dalrymple
"""

import os, re
import pandas as pd

# Gets files for removal.
AI_Hallucination = pd.read_excel('AI_Junk_Removal.xlsx')
AI_Minor_Correction = pd.read_excel('AI_Text_Correction.xlsx')

# Switches to this location and get all result files.
Parent_Directory = os.getcwd()
Parent_Directory = Parent_Directory.rsplit("\\", 3)[0]
Working_Directory = Parent_Directory + r"\Annotation\Large_Language_Model_Annotation"
os.chdir(Working_Directory)
path_list = []

Work_Path = [x[0] for x in os.walk(Working_Directory)]
for path in Work_Path:
    if "Annotation\\" in path:
        if path.endswith("Results"):
            continue
        else:
            path_list.append(path)

for path in path_list:
    os.chdir(path)
    Text_Documents_List = []
    Document_Name_List = []

    for root, dirs, files in os.walk(os.getcwd()):
        for file in files:
            Document_Name_List.append(file) # Add files name to the list.
            with open(os.path.join(root, file), 'r', encoding="utf-8", errors="ignore") as f:
                text = f.read() # Extracts the content of the file.
                Text_Documents_List.append(text) # Add this content to the list.
        
        # Loops through and tries to fix the start of the documents
        for Text in range(0, len(Text_Documents_List)):
            Current_Document_Name = Document_Name_List[Text]

            # If the document doesn't have anything in it skip it.
            if len(Text_Documents_List[Text]) <= 0:
                pass
            text = Text_Documents_List[Text]

            # Identifies the following text and spilts the document on it
            # one group at a time and stitches the document back together after
            # removing it.
            while re.search(r"<h.>", text, re.DOTALL):
                match = re.search(r"<h.>", text, re.DOTALL)
                text = text.split(match.group(), 1)
                text = text[0] + text[1]

            # Does the same as lines description 51-54.
            while re.search(r"</h.>", text, re.DOTALL):
                match = re.search(r"</h.>", text, re.DOTALL)
                text = text.split(match.group(), 1)
                text = text[0] + text[1]

            # Does the same as lines description 51-54.
            while re.search(r"<item.>", text, re.DOTALL):
                match = re.search(r"<item.>", text, re.DOTALL)
                text = text.split(match.group(), 1)
                text = text[0] + text[1]

            # Does the same as lines description 51-54.
            while re.search(r"</item.>", text, re.DOTALL):
                match = re.search(r"</item.>", text, re.DOTALL)
                text = text.split(match.group(), 1)
                text = text[0] + text[1]

            # Does the same as lines description 51-54.
            while re.search(r"<item..>", text, re.DOTALL):
                match = re.search(r"<item..>", text, re.DOTALL)
                text = text.split(match.group(), 1)
                text = text[0] + text[1]

            # Does the same as lines description 51-54.
            while re.search(r"</item..>", text, re.DOTALL):
                match = re.search(r"</item..>", text, re.DOTALL)
                text = text.split(match.group(), 1)
                text = text[0] + text[1]

            # Does the same as lines description 51-54.
            while re.search(r"<Floor course .>", text, re.DOTALL):
                match = re.search(r"<Floor course .>", text, re.DOTALL)
                text = text.split(match.group(), 1)
                text = text[0] + text[1]

            # Does the same as lines description 51-54.
            while re.search(r"</Floor course .>", text, re.DOTALL):
                match = re.search(r"</Floor course .>", text, re.DOTALL)
                text = text.split(match.group(), 1)
                text = text[0] + text[1]
            
            # Removes the hallucination based on what is present with
            # the hallucination csv list, one at time until all documents
            # have had there hallucination's removed.
            for index, row in AI_Hallucination.iterrows():
                while row["AI_Input"] in text:
                    text = text.split(row["AI_Input"], 1)
                    text = text[0] + text[1]
            
            # Identifies the text the requires a minor correction in order
            # to fix document's structure, or xml tagging. It does this one
            # at a time until all minor corrections are complete.
            for index, row in AI_Minor_Correction.iterrows():
                while row["AI_Input"] in text:
                    text = text.split(row["AI_Input"], 1)
                    text = text[0] + row["Fix"] + text[1]

            # Does the same as lines description 51-54.
            while "\n\n\n" in text:
                text = text.split("\n\n\n", 1)
                text = text[0] + text[1]
                
            with open(f"{Current_Document_Name}", "w", encoding="utf-8", errors="ignore") as f:
                f.write(text)

os.chdir(Working_Directory)
