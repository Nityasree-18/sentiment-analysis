# Product Review Sentiment Analysis

## About the Project

Product Review Sentiment Analysis is a Machine Learning mini-project developed using Python. It analyzes customer product reviews and classifies them into three sentiment categories: Positive, Negative, and Neutral.

The project uses the Multinomial Naive Bayes algorithm to predict the sentiment of a given product review and assigns a corresponding star rating based on the prediction.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Machine Learning
- Natural Language Processing (NLP)

## Machine Learning Algorithm

**Multinomial Naive Bayes**

The algorithm is used to classify text reviews based on their words and learned patterns.

## Features

- Reads product reviews from a CSV dataset.
- Converts text into numerical features using CountVectorizer.
- Splits the dataset into training and testing sets (80:20).
- Trains a Multinomial Naive Bayes model.
- Calculates model accuracy.
- Accepts new product reviews from the user.
- Predicts the sentiment of the entered review.
- Displays a star rating based on the predicted sentiment.

## Sentiment Classification

| Sentiment | Rating |
|---|---|
| Positive | ⭐⭐⭐⭐⭐ (5/5) |
| Neutral | ⭐⭐⭐ (3/5) |
| Negative | ⭐ (1/5) |

## Project Structure

```text
Product-Review-Sentiment-Analysis/
│
├── main.py
├── product_reviews.csv
├── requirements.txt
└── README.md
```

## Installation

Install the required Python libraries:

```bash
pip install pandas scikit-learn
```

Alternatively, install dependencies using:

```bash
pip install -r requirements.txt
```

## How to Run the Project

1. Download or clone this repository.
2. Open the project folder.
3. Make sure the CSV dataset is in the same folder as the Python file.
4. Run the following command:

```bash
python main.py
```

5. Enter a product review when prompted.
6. View the predicted sentiment and star rating.

## Sample Output

```text
Model Accuracy: XX.XX %

Enter Product Review: This product is amazing!

============== RESULT ==============
Review    : This product is amazing!
Sentiment : Positive
Rating    : ⭐⭐⭐⭐⭐ (5/5)
====================================
```

*Note: The accuracy value depends on the dataset and train-test split.*

## Future Enhancements

- Implement text preprocessing techniques.
- Add a graphical user interface.
- Visualize sentiment distribution using charts.
- Experiment with other Machine Learning algorithms.

## Author

G.Nitya Sree

## Project Type

Machine Learning Mini Project
