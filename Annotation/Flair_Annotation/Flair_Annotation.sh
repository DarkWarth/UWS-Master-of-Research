#!/bash/bin

## Load required models.
pip install flair
pip install scispacy==0.5.1
pip install https://s3-us-west-2.amazonaws.com/ai2-s2-scispacy/releases/v0.5.1/en_core_sci_sm-0.5.1.tar.gz
pip install flair[word-embeddings]

echo "Running flair annotation on open source data."

python3 Flair_Annotation.py

echo "All Flair open source model's have been trained."

