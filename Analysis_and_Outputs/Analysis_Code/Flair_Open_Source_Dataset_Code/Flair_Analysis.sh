#!/bin/sh

echo "Correcting labels to the required format."
python3 Flair_Open_Source.py

echo "Matching results to gold standard."
python3 Match_Assignment.py

echo "Converting results into TP, FP and FN."
python3 Result_Assignment.py

echo "Calculating results for each run."
python3 Run_Analysis.py

echo "Calculating results for the average of each model."
python3 Average_Analysis.py
python3 Model_Analytics.py

echo "All documents and run's have been analysised, with results avaliable now at:
Master_Research/Model_Results_Outputs/All_Outputs/Flair_Open_Source/Complete_Results
Master_Research/Model_Results_Outputs/All_Outputs/Flair_Open_Source/Complete_Average_Results"

