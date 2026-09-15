#!/bin/sh

for folder in */; do
	# Gets all files.
        folder_name="${folder%/}"

	# Get's all parts of the word's seperated by _.
        IFS='_' read -r part1 part2 part3 <<< "$folder_name"

	# Should covert this to lowercase.
	part1="${part1,,}"

        number = 1

	# Runs docker container 5 times.
	while ((number < 5)); do
                docker run --name {$part1}_{$number} e- PYTHONUNBUFFERED=1 {$part1}_container

        	((number++))
	done

done
