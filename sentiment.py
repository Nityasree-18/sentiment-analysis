
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

data = pd.read_csv("product_reviews.csv")

X = data["Text"]
y = data["Label"]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = MultinomialNB()
model.fit(X_train, y_train)

prediction = model.predict(X_test)
accuracy = accuracy_score(y_test, prediction)

print("Model Accuracy:", round(accuracy * 100, 2), "%")

review = input("Enter Product Review: ")

review_vector = vectorizer.transform([review])
result = model.predict(review_vector)[0]

if result == "Positive":
    stars = 5
elif result == "Neutral":
    stars = 3
else:
    stars = 1

print("\n============== RESULT ==============")
print("Review    :", review)
print("Sentiment :", result)
print("Rating    :", "⭐" * stars, f"({stars}/5)")
print("====================================")
