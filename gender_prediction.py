import nltk
from nltk.corpus import names
import random

# Download NLTK data (only first time)
nltk.download('names')

# Feature extractor function
def gender_features(word):
    return {
        'first_letter': word[0].lower(),
        'last_letter': word[-1].lower(),
        'length': len(word)
    }

# Load dataset from NLTK
male_names = [(name, 'male') for name in names.words('male.txt')]
female_names = [(name, 'female') for name in names.words('female.txt')]

# Combine and shuffle
data = male_names + female_names
random.shuffle(data)

# Extract features and labels
featuresets = [(gender_features(name), gender) for (name, gender) in data]

# Train-test split (80% train, 20% test)
train_size = int(len(featuresets) * 0.8)
train_set = featuresets[:train_size]
test_set = featuresets[train_size:]

# Train Naive Bayes classifier
classifier = nltk.NaiveBayesClassifier.train(train_set)

# Evaluate accuracy
accuracy = nltk.classify.accuracy(classifier, test_set)
print(f"Model Accuracy: {accuracy:.2f}")

# Show most important features
classifier.show_most_informative_features(10)

# Predict on user input
while True:
    name = input("Enter a name (or 'exit'): ")
    if name.lower() == 'exit':
        break

    prediction = classifier.classify(gender_features(name))
    print(f"Predicted Gender: {prediction}")
