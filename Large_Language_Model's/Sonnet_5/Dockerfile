FROM ubuntu:24.04

# Update package lists and install curl
RUN apt-get update && apt-get install -y curl \
	vim \
	npm \
	python3 \
	python3-pip

RUN npm install -g @anthropic-ai/claude-code

# Makes Directory to store all working information.
WORKDIR /text_extractor

# Copys all content into the prescribed direcotry.
COPY . /text_extractor

# Installs all required packages to run in python.
RUN pip install --no-cache-dir --break-system-packages -r requirements.txt

# Lauches Claude
CMD claude
