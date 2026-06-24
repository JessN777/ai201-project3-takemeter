# Copy this script into Colab if you are not using the starter notebook.
# It expects data/labeled_music_discourse.csv with columns: text,label.
#
# pip install transformers datasets evaluate scikit-learn accelerate
#
# Then run a standard AutoModelForSequenceClassification fine-tune using:
# model_name = "distilbert-base-uncased"
# learning_rate = 2e-5
# epochs = 3
# train/validation/test split = 70/15/15
#
# The course starter notebook is still the recommended path because it already
# includes Groq baseline, metrics, and confusion matrix export cells.
