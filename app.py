import streamlit as st
import pickle
import pandas as pd

# Load model and data
knn_model = pickle.load(open("knn_model.pkl", "rb"))
df = pickle.load(open("songs.pkl", "rb"))

# Features (same as notebook)
features = [
    'popularity','danceability','energy','loudness','speechiness',
    'acousticness','instrumentalness','liveness','valence','tempo'
]

# Scale features again (important!)
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df[features])


# Recommendation function
def recommend_songs(song_name, num_recommendations=5):

    matches = df[df['track_name'].str.lower() == song_name.lower()]

    if matches.empty:
        return None

    index = matches.index[0]
    input_genre = df.iloc[index]['track_genre']

    distances, indices = knn_model.kneighbors(
        [X_scaled[index]],
        n_neighbors=100
    )

    song_indices = indices[0][1:]

    results = []
    seen_artists = set()

    for i in song_indices:
        artist = df.iloc[i]['artists']
        genre = df.iloc[i]['track_genre']

        if genre == input_genre and artist not in seen_artists:
            results.append(i)
            seen_artists.add(artist)

        if len(results) == num_recommendations:
            break

    return df[['track_name','artists']].iloc[results]


# UI starts here
st.set_page_config(page_title="Smart Playlist Generator", layout="centered")

st.markdown(
    """
    <style>
    .stApp {
        background-color: #0f172a;
        color: white;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🎧 Smart Playlist Generator")
st.write("Get song recommendations instantly 🎶")

# Input
song_input = st.text_input("Enter a song name:")

# Button
if st.button("Generate Playlist"):

    if song_input == "":
        st.warning("Please enter a song name")
    
    else:
        recommendations = recommend_songs(song_input)

        if recommendations is None:
            st.error("Song not found in dataset 😢")
        else:
            st.success("Here’s your playlist 🎵")

            for i, row in recommendations.iterrows():
                st.write(f"🎶 {row['track_name']} — {row['artists']}")