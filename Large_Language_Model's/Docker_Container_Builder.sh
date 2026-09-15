#!/bin/sh

# Loops through each folder until each docker container is built.
for dir in */; do
	# Goes to location were all files are located for build docker images.
	cd $dir
	
	# This will build all containers one after another until all are built.
	bash Docker_Setup.sh
	
	# Goes back to original directory
	cd ..
done
