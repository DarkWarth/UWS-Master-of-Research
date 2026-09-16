# -*- coding: utf-8 -*-
"""
Created on Sat Mar 29 12:11:48 2025

@author: Lachlan
This python script is using to train all the flair models I wish to use and runs. 
A test sentence to ensure all the models work as expected within Python.

Note for this the following package needs to be installed scispacy.
"""

from flair.data import Sentence, MultiCorpus
from flair.datasets.biomedical import HUNER_CHEMICAL_CHEBI, BIGBIO_NER_CORPUS, NCBI_DISEASE
import Flair_Model_Training_Setup

## Run this once to ensure that Anat_EM loads. Just unhash it out.
#from datasets import load_dataset
#dataset = load_dataset("bigbio/anat_em", "anat_em_source", trust_remote_code=True)


# Sets up model to train a Flair model on the NCBI_Disease's dataset.
def Training_NCBI():
    # NCBI Training Set
    Dataset = NCBI_DISEASE() # Imports NCBI_Disease dataset for analysis.
    Model_Name= "Flair_NCBI_Disease"
    Flair_Model_Training_Setup.Training_Flair_Model(Dataset, Model_Name) # Trains the model
    Test_Sentence = Sentence('The individual suffer a myocardial infarction.')
    Test_Output = Flair_Model_Training_Setup.Testing_Flair_Model(Model_Name, Test_Sentence) # Tests the model.
    print(Test_Output)

# Sets up model to train a Flair model on the ANAT_EM's dataset.
def Training_ANAT(): # This doesn't work need to find out why.
    # ANAT Training Set
    Dataset = BIGBIO_NER_CORPUS("anat_em") # Imports ANAT_EM dataset for analysis.
    Model_Name= "Flair_ANAT_EM"
    Flair_Model_Training_Setup.Training_Flair_Model(Dataset, Model_Name) # Trains the model
    Test_Sentence = Sentence('The individual suffer a attack heart.')
    Test_Output = Flair_Model_Training_Setup.Testing_Flair_Model(Model_Name, Test_Sentence) # Tests the model.
    print(Test_Output)

# Sets up model to train a Flair model on the CHEBI's dataset.
def Training_HUNER_CHEMICAL_CHEBI():
    # CHEBI Training set
    Dataset = HUNER_CHEMICAL_CHEBI() # Imports CHEBI dataset for analysis.
    Model_Name= "Flair_HUNER_CHEBI"
    Flair_Model_Training_Setup.Training_Flair_Model(Dataset, Model_Name) # Trains the model
    Test_Sentence = Sentence('The individual suffer a stroke in the heart and require paracetamol.')
    Test_Output = Flair_Model_Training_Setup.Testing_Flair_Model(Model_Name, Test_Sentence) # Tests the model.
    print(Test_Output)

# Sets up model to train a Flair model on the NCBI_Disease's, CEMP and NCBI_Disease dataset.
def Training_Multi():
    # Multi Training sets
    Dataset = MultiCorpus([NCBI_DISEASE(), BIGBIO_NER_CORPUS("anat_em"), HUNER_CHEMICAL_CHEBI()]) #Imports Multiple datasets for analysis.
    Model_Name= "Flair_MultiCorpus"
    Flair_Model_Training_Setup.Training_Flair_Model(Dataset, Model_Name) # Trains the model
    Test_Sentence = Sentence('The individual suffer a myocardial infarction in the heart and require paracetamol.')
    Test_Output = Flair_Model_Training_Setup.Testing_Flair_Model(Model_Name, Test_Sentence) # Tests the model.
    print(Test_Output)

def Training():
    Training_NCBI()
    print("NCBI model has been trained.")
    Training_ANAT()
    print("ANAT model has been trained.")
    Training_HUNER_CHEMICAL_CHEBI()
    print("CEMP model has been trained.")
    Training_Multi()
    print("Multiple Corpus has been trained.")
    
# This will run the training for all models one after another.
Training()