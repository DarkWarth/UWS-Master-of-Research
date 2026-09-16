#!/bin/sh

echo "Correcting files formating."
python3 AWS_Format_Correction.py

echo "Removing and correcting categories labels."
python3 AWS_Category_Correction.py

echo "Matching results to gold standard."
python3 Match_Assignment.py

echo "Coverting results into TP, FP and FN."
python3 Result_Assignment.py

echo "Calculating Result's."
python3 Run_Analysis.py

echo "All document's have been analysised with result's avaliable at:
Master_Research/Model_Results_Outputs/All_Outputs/AWS_Outputs/Complete_Results"
