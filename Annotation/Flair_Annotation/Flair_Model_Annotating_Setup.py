# -*- coding: utf-8 -*-
"""
Created on Sat Mar 29 11:08:08 2025

@author: lachl

"""
import os
import pandas as pd
from flair.models import SequenceTagger
from flair.data import Sentence

def Annotations(Data_Directory: str, Model_Name: str):
    '''
    This is runs the annotation of text files within a directory. It also takes the model which is a string and 
    uses this as a directory to conduct annotations and annotated the directory were the tagger is located and lastly
    is in which is the name of the csv is saved.
    Arg:
        * Data_Directory: str
            * Location of text file/s to which to be annotated. This is a directory.
        * Model_Name: str
            * Name of the model.
    '''
    parent = os.getcwd()
    parent = parent.rsplit("\\", 1)[0]
    if "Natural_Language_Processing" in parent:
        parent = parent.rsplit("\\", 1)
        parent = parent[0]
    os.chdir(parent + r"\Natural_Language_Processing\Text_Files\N2C2_2018_txt")

    Text_Documents = [] # Makes a empty list which will contain at the data within a file.
    Document_Name_List = [] # Makes a list containing all the file names.
    for root, dirs, files in os.walk(os.getcwd()):
        for file in files:
            Document_Name_List.append(file) # Add them to the files_list list.
            with open(os.path.join(root, file), 'r') as f:
                text = f.read() # Reads all the words within a file
                Text_Documents.append(text) # Add this to the list.
    
    # Loads Model for running over text documents.
    os.chdir(parent + r'\Natural_Language_Processing\resources\taggers\\' + Model_Name) # Loads model data.
    tagger = SequenceTagger.load("best-model.pt")
    
    # Makes dataframe to store data.
    Output = pd.DataFrame(columns=['Source', 'Start', 'Text','Tag','Score'])
    
    #Loop through all files.
    for i in range(0, len(Text_Documents)):
        mdata = Sentence(Text_Documents[i]) # Makes the data set into sentences.
        tagger.predict(mdata) # Runs the predictions
        Tok = mdata # Stores all the predictions
        mdata = mdata.to_dict(tag_type='ner') # Stores all the data into a dictionary.
        
     # Extract text, tag and score
        for entity in Tok.get_spans('ner'):
             Text = entity.text # Gets the word being analysised.
             Start_Character = entity.start_position # Gets the start position.
             Tag =  entity.tag # Gets the tag variable.
             Score = entity.score # Gets the classification score.
             Individual_Output = pd.DataFrame({'Source': Document_Name_List[i], 'Start': [Start_Character], 'Text':[Text], 'Tag':[Tag], 'Score':[Score]}) # Makes all lists into a dataframe.
             Output = pd.concat([Output,Individual_Output], ignore_index=True) # Combines dataframe together.
             
    # This changes to the correct directory in which the data is to be stored.
    os.chdir(parent + r'\Natural_Language_Processing\Outputs') # Loads model data.
    Output.to_csv(Model_Name + "_" + Data_Directory +'_Output.csv')