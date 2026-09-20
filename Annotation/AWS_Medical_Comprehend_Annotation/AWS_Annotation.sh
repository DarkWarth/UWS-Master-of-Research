#!/bash/bin

cd ../..

# Moves Text file to the required location.
cp -r N2C2_2018_Track_2_Data/Selected_2018_Track_2_Raw_Medical_Discharge_Summaires/  Annotation/Flair_Annotation/

# Move back to original directory.
cd -

python3 AWS_Annotation.py

# Removing Text files once container is established.
rm -r Selected_2018_Track_2_Raw_Medical_Discharge_Summaires
