# -*- coding: utf-8 -*-
"""
Created on Sat Mar 29 10:56:13 2025

@author: Lachlan

This is the setup required to established a training protocol for a
dataset or set of datasets.
"""

from flair.embeddings import WordEmbeddings, FlairEmbeddings, StackedEmbeddings
from flair.models import SequenceTagger
from flair.trainers import ModelTrainer
import torch, flair

def Training_Flair_Model(corpus, Model_Name: str):
    '''
    This sets up the basis of what is needed establish a training protocol. This uses the flair method of analysis.
    This takes the Dataset which is a Corpus which is used for training of the corpus on flair and the second element
    is a name to which the corpus is to be saved under. This will used significant computer resources amd will take
    significant time to run the training.
    Arg:
        * Dataset:
            * A corpus
        * Name: str
            * A Directory
    '''
    torch.cuda.is_available()
    flair.device = torch.device("cpu")
    label_type = 'ner' # What label you would like to analysis
    label_dict = corpus.make_label_dictionary(label_type=label_type) # Makes the labels based on information in the corpus.
    embedding_types = [WordEmbeddings('glove'), FlairEmbeddings('news-forward'), FlairEmbeddings('news-backward')] # initialize embedding stack with Flair and GloVe
    embeddings = StackedEmbeddings(embeddings=embedding_types) # initialize embedding stack with Flair and GloVe
    tagger = SequenceTagger(hidden_size=256, embeddings=embeddings, tag_dictionary=label_dict, tag_type=label_type, use_crf=True) # Initialize sequence tagger
    trainer = ModelTrainer(tagger, corpus) # Initialize trainer
    trainer.train(f"resources/taggers/{Model_Name}", learning_rate=0.1, mini_batch_size=32, max_epochs=150)
    torch.cuda.empty_cache()
    
def Testing_Flair_Model(Model_Name: str, Test_Sentence: str):
    '''
    This is about testing wether the above method works in actual and has successful performed training correctly.
    Through this it takes a string: Dataset which is then applied to directory which is used to extract the model
    which has been trained and another string which consists of a sentence. This is feed into print statement which
    is used to determine wether it can actually detect key words.
    Arg:
        * Name: str
            * A string which is used as part of a directory.
        * Sentence: str
            * A setence containg a test sentence which should have a word that should be detected.
    '''
    classifier = SequenceTagger.load(f'resources/taggers/{Model_Name}/final-model.pt') #Load the model
    classifier.predict(Test_Sentence) # Predict what has occured in the model on the sentence.
    print(Test_Sentence.to_tagged_string()) # Print the outcome. Note this only applies to full setence and is not based on tokenization yet.