import nltk
from nltk.corpus import names
import random
nltk.download('names')

def generate_name(word):
    return {
        'first_letter':word[0].lower(),
        'last_letter':word[-1].lower(),
        'len':len(word)
    }

maleNames = [(name,'male') for name in names.words('male.txt')]
femaleNames = [(name,'female') for name in names.words('female.txt')]

allNames = maleNames + femaleNames
random.shuffle(allNames)

features = [(generate_name(name),gender) for (name,gender) in allNames]

train_size = int(len(features) * 0.8)
train_data = features[:train_size]
test_data = features[train_size:]
classifier = nltk.NaiveBayesClassifier.train(train_data)

accuracy = nltk.classify.accuracy(classifier,test_data)
print(f"accuracy = {accuracy}")

classifier.show_most_informative_features(10)

while True:
    name = input("Enter a name or (exit) :")


    if name.lower() == 'exit':
        break

    predict = classifier.classify(generate_name(name))
    print(f"Predicted Gender: {predict}")
