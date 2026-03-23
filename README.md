# 🎧 Smart Playlist Generator
- A Machine Learning-based music recommendation system that generates personalized playlists using a K-Nearest Neighbors (KNN) algorithm.

## 🚀 Features
- Recommends similar songs based on input
- Uses KNN algorithm for similarity detection
- Simple and interactive UI built with Streamlit

## 🧠 How It Works
- Songs are represented as feature vectors
- A trained KNN model finds nearest neighbors (similar songs)
- Recommendations are displayed via a Streamlit web app

## 🛠️ Tech Stack
- Python
- Streamlit
- Scikit-learn (KNN)
- Pandas & NumPy

## 📂 Project Structure
SMART_PLAYLIST_GENERATOR/
├── app.py
├── knn_model.pkl
├── songs.pkl
├── requirements.txt
└── README.md

## ▶️ How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Run the Streamlit app:
   streamlit run app.py

3. Open in browser:
   http://localhost:8501

## 📌 Future Improvements
- Spotify API integration
- Mood-based playlist generation
- Better UI/UX design

## ⚠️ Note
- Make sure all files (model and dataset) are in the same folder as app.py before running.
