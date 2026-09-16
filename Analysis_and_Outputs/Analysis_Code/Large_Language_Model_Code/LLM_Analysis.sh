#!/bin/sh

## Runs through each python code to analysis and get result.

echo "Loading all required packages if not already installed."
pip install -qq pandas
pip install -qq openpyxl

echo "Running through script to make correction and remove error's within the document made by the AI."
python3 Text_Fixing.py

echo "Running through script to extract tag's from the each document and run."
python3 Tag_Extraction.py

echo "Assigning match's to the tags based on wether the are correct when compared to the gold standard."
python3 Match_Assignment.py

echo "Converting the match's to TP, FP and gathering all the FN for each document and run."
python3 Result_Assignment.py

echo "Analysising the results for each model, and run. Getting it's metric's."
python3 Run_Analysis.py

echo "Analysising the average effectiveness for each model. Getting it's metric's."
python3 Average_Analysis.py
python3 Model_Analytics.py

echo "All documents and run's have been analysised and results for everything are now avaliable."
