# 📝 Sentiment Feedback Portal  
### AI-Powered Customer Feedback Analysis System using Flask, NLP & MySQL

The **Sentiment Feedback Portal** is a full-stack Machine Learning project that allows users to submit feedback, automatically analyze its sentiment using an NLP classifier, and store the results in a MySQL database.  
It features a clean front-end UI, a Python/Flask backend, and a trained sentiment analysis model built using Scikit-learn.

---

## 🚀 Features

### ✔ User Feedback Submission  
Users submit any text feedback through a simple, responsive UI.

### ✔ Real-Time Sentiment Prediction  
The ML model classifies feedback into:
- **Positive**
- **Negative**
- **Neutral**

### ✔ Database Storage (MySQL)  
Every feedback entry is stored with:
- Text
- Sentiment
- Timestamp

### ✔ Admin Dashboard *(Optional Enhancement)*  
You can expand the project to include:
- View all feedback
- Analytics dashboard
- Export CSV

---

## 🧠 Machine Learning Model

This project uses:
- **TF-IDF Vectorization**
- **Logistic Regression / SVM Classifier**
- **Pretrained sentiment_model.pkl**
- **vectorizer.pkl**

You can replace the dataset with:
- IMDB reviews  
- Twitter sentiment dataset  
- Amazon/Yelp reviews  
- Custom feedback dataset  

---

## 🗂️ Project Structure

