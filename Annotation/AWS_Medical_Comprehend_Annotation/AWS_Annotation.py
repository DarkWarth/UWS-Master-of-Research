# -*- coding: utf-8 -*-
"""
Created on Sat Jul 26 10:23:41 2025

@author: lachl
"""

import boto3, os, json
from langchain_text_splitters import RecursiveCharacterTextSplitter

################################################################################
# Connecting to AWS in python.
################################################################################

# open cmd and type "aws configure":
# Set AWS ACCESS KEY ID: ################### use your unique id.
# Set AWS SECRET ACCESS KEY: #################### use your unique key.
# Set Default Region Name: ap-southeast-2 # Local server for our testing.
# Set Default output format: Json

# Ensure that the user has the correct policys enabled: ComprehendMedicalFullAccess
client = boto3.client(service_name='comprehendmedical', region_name='ap-southeast-2')

################################################################################

def AWS_Annotation(Unannotated: str, Annotated: str):
    os.chdir(Unannotated) # Changes to working directory.

    Text_Documents = [] # Makes a empty list which will contain at the data within a file.Add commentMore actions
    Document_Name_List = [] # Makes a list containing all the file names.
    for root, dirs, files in os.walk(os.getcwd()):
        for file in files:
            Document_Name_List.append(file) # Add them to the files_list list.
            with open(os.path.join(root, file), 'r') as f:
                text = f.read() # Reads all the words within a file
                Text_Documents.append(text) # Add this to the list.
                
    os.chdir("../../") # Moves up working directory.
    os.chdir(Annotated) # Moves up working directory.

    for Document in range(0, len(Text_Documents)):
        Analysised_File = {}
        Current_Document_Text = str(Text_Documents[Document])
        Current_Document_Name = Document_Name_List[Document]
        Document_splitter = RecursiveCharacterTextSplitter(chunk_size=20000, chunk_overlap=0) # 1 cost chunk per 100 characters.
        Document_Chunks = Document_splitter.split_text(Current_Document_Text)

        print(Current_Document_Name)

        for Chunk in range(0, len(Document_Chunks)):
            Chunk_Analysis = client.detect_entities_v2(Text=Document_Chunks[Chunk])           
            # This adds in additional chunks and adjusts the start and end characters.
            # based on current chunk position.
            if len(Analysised_File) != 0:
                for entity in Chunk_Analysis["Entities"]:
                    
                    # Updated's the outputs to match current document chunk.
                    # This does this for main category.
                    entity["BeginOffset"] = entity["BeginOffset"] + (Chunk*20000)
                    entity["EndOffset"] = entity["EndOffset"] + (Chunk*20000)
                    
                    # Updates the output to match the current document chunk.
                    # This does this for all attributes.
                    if len(entity) == 9:
                        for Attribute_Num in range(0, len(entity["Attributes"])):
                            entity["Attributes"][Attribute_Num]["BeginOffset"] = entity["Attributes"][Attribute_Num]["BeginOffset"] + (Chunk*20000)
                            entity["Attributes"][Attribute_Num]["EndOffset"] = entity["Attributes"][Attribute_Num]["EndOffset"] + (Chunk*20000)
                    
                    # Once all element's in entity have been updated to have correct value
                    # add it into the Analysised File dict.
                    Analysised_File["Entities"].append(entity)
                
                for Attribute in Chunk_Analysis["UnmappedAttributes"]:
                    Attribute["Attribute"]["BeginOffset"] = Attribute["Attribute"]["BeginOffset"]+ (Chunk*20000)
                    Attribute["Attribute"]["EndOffset"] = Attribute["Attribute"]["EndOffset"]+ (Chunk*20000)  
                    
                    # Once all elements in Attribute have been updated they are
                    # then added back into Analysised File Dict.
                    Analysised_File["UnmappedAttributes"].append(Attribute)

                        # Adds chunk into Analysised files.
            if len(Analysised_File) == 0:
                Analysised_File.update(Chunk_Analysis)
        
        Document = Current_Document_Name.rsplit(".", maxsplit=1)
        with open(Document[0] + ".json", 'w') as f:
            json.dump(Analysised_File, f)

################################################################################
def AWS_Annotation_All():  
    Unannotated = r"Text_Files/N2C2_2018_txt"
    Annotated = r"Outputs/AWS_Output"
    AWS_Annotation(Unannotated, Annotated)     

AWS_Annotation_All()