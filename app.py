# import streamlit as st
# import pickle
# import pandas as pd
# import requests


# def fetch_poster(movie_id):
#     url = f"https://api.themoviedb.org/3/movie/{movie_id}"
#     params = {
#         "api_key": "28fd56af0c8a20d493699a45c3f6eb01",
#         "language": "en-US"
#     }

#     try:
#         response = requests.get(url, params=params, timeout=5)
#         response.raise_for_status()  # raises error for 4xx/5xx
#         data = response.json()

#         if data.get("poster_path"):
#             return "https://image.tmdb.org/t/p/w500" + data["poster_path"]
#         else:
#             return "https://via.placeholder.com/500x750?text=No+Poster"

#     except requests.exceptions.RequestException as e:
#         print("Error fetching poster:", e)
#         return "https://via.placeholder.com/500x750?text=Error"


# def recommend(movie):
#     movie_index = movies[movies['title'] == movie].index[0]
#     distances = similarity[movie_index]
#     sorted_movies = sorted(list(enumerate(distances)), reverse = True, key = lambda x:x[1])[1:6]
#     recommended_movie = []
#     recommended_movie_posters = []
#     for i in sorted_movies:
#         movie_id = movies.iloc[i[0]].movie_id

#         recommended_movie.append(movies.iloc[i[0]].title)

#         recommended_movie_posters.append(fetch_poster(movie_id))
#     return recommended_movie, recommended_movie_posters

# st.title("Movie Recommendation System")

# movies = pickle.load(open("movies5000.pkl", "rb"))
# similarity = pickle.load(open("similarity.pkl", "rb"))


# selected_movie_name = st.selectbox("Select a movie you like:", movies['title'].values)

# if st.button("Recommend"):
#     names, posters = recommend(selected_movie_name)
    
#     col1, col2, col3, col4, col5 = st.columns(5)
#     with col1:
#         st.text(names[0])
#         st.image(posters[0])
#     with col2:
#         st.text(names[1])
#         st.image(posters[1])
#     with col3:
#         st.text(names[2])
#         st.image(posters[2])
#     with col4:
#         st.text(names[3])
#         st.image(posters[3])
#     with col5:
#         st.text(names[4])
#         st.image(posters[4])


import streamlit as st
import pickle
import requests

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at top, #1b2735, #090a0f);
    color: white;
}

/* Title */
h1 {
    text-align: center;
    font-size: 3.2rem;
    font-weight: 800;
    background: linear-gradient(90deg, #ff416c, #ff4b2b);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #aaa;
    margin-bottom: 30px;
}

/* Selectbox */
div[data-baseweb="select"] > div {
    background-color: rgba(255,255,255,0.08);
    border-radius: 14px;
    border: 1px solid rgba(255,255,255,0.15);
}

/* Button */
.stButton > button {
    background: linear-gradient(135deg, #ff416c, #ff4b2b);
    color: white;
    font-size: 18px;
    padding: 12px 32px;
    border-radius: 16px;
    border: none;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    transform: scale(1.07);
    box-shadow: 0px 0px 30px rgba(255,65,108,0.6);
}

/* Movie Card */
.movie-card {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(12px);
    border-radius: 20px;
    padding: 12px;
    text-align: center;
    transition: all 0.3s ease;
}

.movie-card:hover {
    transform: translateY(-12px) scale(1.05);
    box-shadow: 0px 15px 35px rgba(0,0,0,0.7);
}

.movie-title {
    font-size: 16px;
    font-weight: 600;
    margin-top: 12px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- FUNCTIONS ----------------
@st.cache_data(show_spinner=False)
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}"
    params = {
        "api_key": "28fd56af0c8a20d493699a45c3f6eb01",
        "language": "en-US"
    }

    try:
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()
        data = response.json()

        if data.get("poster_path"):
            return "https://image.tmdb.org/t/p/w500" + data["poster_path"]
        else:
            return "https://via.placeholder.com/500x750?text=No+Poster"

    except:
        return "https://via.placeholder.com/500x750?text=Error"


def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_names = []
    recommended_posters = []

    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_names.append(movies.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_names, recommended_posters

# ---------------- LOAD DATA ----------------
movies = pickle.load(open("movies5000.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))

# ---------------- UI ----------------
st.markdown("<h1>🎬 AI Movie Recommendation System</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Discover movies powered by Machine Learning ✨</p>", unsafe_allow_html=True)

selected_movie_name = st.selectbox(
    "🎥 Select a movie you like",
    movies['title'].values
)

st.markdown("<br>", unsafe_allow_html=True)

# ---------------- RECOMMEND BUTTON ----------------
if st.button("🚀 Recommend Movies"):
    with st.spinner("Finding movies you’ll love 🍿"):
        names, posters = recommend(selected_movie_name)

    st.markdown("<br>", unsafe_allow_html=True)
    cols = st.columns(5)

    for idx, col in enumerate(cols):
        with col:
            st.markdown(
                f"""
                <div class="movie-card">
                    <img src="{posters[idx]}" style="width:100%; border-radius:16px;">
                    <div class="movie-title">{names[idx]}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
