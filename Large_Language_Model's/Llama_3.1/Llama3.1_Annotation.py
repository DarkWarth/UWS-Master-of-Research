# -*- coding: utf-8 -*-
"""
Created on 22/02/2026

@author: Lachlan Dalrymple

This code is intended to take raw discharge summaries and add xml tags
to them based on wether they match the tags selected by N2C2. It will 
then return the underlying document with the xml tags in a output folder.
Their is a set to remove any additions the AI may have added and the 
annotated document is stiched back together before it is added to the
output folder.

input:
    - Discharge Summaries: (This is done by giving it a directory
                            containing the discharge summaries.)
    - AI model: (The AI model you have selected to add xml tags.)
    
output:
    - Annotated Discharge Summaries: (This is done by giving it a
                            directory to which it can store the
                            annotated discharge summaries.)
"""

# Required packages
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import ChatOllama
import os, time

# Getting working directory then changes to directory containing records
# to be annotated.
parent = os.getcwd()
os.chdir("Text_Files/N2C2_2018_txt")

# Extracts all text files that needs to be annotated and adds them to a list
# including the files name so that it can be found later.
Text_Documents_List = []
Document_Name_List = []

for root, dirs, files in os.walk(os.getcwd()):
    for file in files:
        Document_Name_List.append(file) # Add files name to the list.
        with open(os.path.join(root, file), 'r') as f:
            text = f.read() # Extracts the content of the file.
            Text_Documents_List.append(text) # Add this content to the list.
            
# Set up the AI and any parameters required for it to work. 
model = ChatOllama(#base_url="http://host.docker.internal:11434",
                   model="llama3.1:8b", temperature=0, model_provider="ollama")

# Pulls the text document out one at a time for analysis and splits them up
# based on chunk size.
for Document in range(0, len(Text_Documents_List)):
    Current_Text_Document = str(Text_Documents_List[Document])
    Current_Document_Name = Document_Name_List[Document]
    
    Document_Splitter = RecursiveCharacterTextSplitter(chunk_size=6000, chunk_overlap=20)
    Document_Chunks = Document_Splitter.split_text(Current_Text_Document)
    
    Annotated_List = [] # Stores the annotated chunks prior to removing any
    # message the AI added with the response.
    Fixed_Annotated_List = [] # Here is the annotated chunks with the AI
    # message removed.
    single_file = time.time() 
    
    # Feeds each chunk into the AI one at a time and has the AI analysis it
    # to add xml tags based on the prompt below.
    for Chunk in range(0, len(Document_Chunks)):
        prompt = ChatPromptTemplate.from_template("""
        Using the following document: {input}. Complete the following task without any other changes to the document:
        Add xml tags to any medication within the text <drug> </drug>
        Add xml tags to any frequency for medication being given within the text <frequency> </frequency>
        Add xml tags to medication form in the text: <form> </form>Add xml tags to strength of the medication in the text: <strength> </strength>
        Add xml tags to route the medication is to be delivered in the text: <route> </route>
        Add xml tags to medications dosage in the text: <dosage> </dosage>
        Add xml tags to route of the medication in the text: <route> </route>
        Add xml tags to reason for coming to hospital in the text: <reason> </reason>
        """)
        Current_Document_Chunks = Document_Chunks[Chunk]
        prompt = prompt.invoke({"input": Current_Document_Chunks})
        response = model.invoke(prompt) # Runs the AI on the prompt and input.
        
        # Adds the response to a list so that it can have all the AI junk removed
        # from it and so that it can be stiched back together properly.
        Annotated_List.append(response.content)
        
    print(str(Current_Document_Name +" took: "+ time.strftime("%H:%M:%S", time.gmtime(time.time() - single_file))))

    # This is to take the annotated chunks and remove any message the AI has
    # added to the document.
    for Annotated_Chunk in Annotated_List:
        if "```" in Annotated_Chunk:
            Fixed_Annotated_Chunk = Annotated_Chunk.split("```")[1]
        else:
            Fixed_Annotated_Chunk = Annotated_Chunk.split("\n", 1)[1]
            Fixed_Annotated_List.append(Fixed_Annotated_Chunk)
    #i = 0
    #for Annotated_Chunk in Fixed_Annotated_List:
    #    if "Note" in Annotated_Chunk:
    #        Fixed_Annotated_Chunk = Annotated_Chunk.split("Note")[0]
    #        Fixed_Annotated_List[i] = Fixed_Annotated_Chunk
    #    i = i + 1
    
    # Here is where the document is stiched back together hopefully with
    # effecting the start and stop characters.
    Annotated_Document = ""
    for Annotated_Chunk in Fixed_Annotated_List:
        Annotated_Document = Annotated_Document + Annotated_Chunk
    
    # Switch back to the output directory and save the annotated record
    # in the desired directory.
    os.chdir(parent)
    os.chdir("outputs/Extract_Run_5/2018")
    with open(f"{Current_Document_Name}", "w") as f:
        f.write(Annotated_Document)