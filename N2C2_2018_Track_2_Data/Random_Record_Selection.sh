#!/bin/sh

# Selecting Records:
python3 Random_Record_Selector.py
echo"Random records selected."

# Assigning records:
tail -n +2 Randomly_Selected_Medical_Discharge_Summaries.csv | while IFS=, read -r file; do
    cp -- "/2018_Track_2_Raw_Medical_Discharge_Summaires/${file}.txt" /Selected_2018_Track_2_Raw_Medical_Discharge_Sumammries/
done

# Assigning gold standard:
tail -n +2 Randomly_Selected_Medical_Discharge_Summaries.csv | while IFS=, read -r file; do
    cp -- "/2018_Track_2_Gold_Standard/${file}.ann" /Selected_2018_Track_2_Gold_Standard/
done

echo"All record's have been transferred and are ready for analysis."
