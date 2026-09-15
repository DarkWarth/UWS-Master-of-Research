#!/bin/sh

# Moving to correct working directory.
cd ../..

# Moves Text file to the required location.
cp -r N2C2_Files/Text_Files/ Docker_Virtual_Machines_and_Apptainer/Phi_Docker/

# Move back to original directory.
cd -

# Sets up Docker Image.
docker build -t phi_container .

# Removing Text files once container is established.
rm -r Text_Files
