# Use this version of Python
FROM python:3.12.7

# Makes this a working directory to hold everything in the container
WORKDIR /text_extractor

# Copies all content into the container
COPY . /text_extractor

# Install all requirements required for the python script to run correctly:
RUN pip install -r requirements.txt

# Change permission of the following file
RUN chmod +x main_script.sh

# Run the python script
CMD ["./main_script.sh"]
