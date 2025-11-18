import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
import pickle

nltk.download('vader_lexicon')

def train_model():
    sia = SentimentIntensityAnalyzer()

    # Save the model (VADER simply needs the analyzer object)
    with open("sentiment_model.pkl", "wb") as f:
        pickle.dump(sia, f)

    print("VADER model saved successfully!")

if __name__ == "__main__":
    train_model()
