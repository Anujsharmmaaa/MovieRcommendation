import streamlit as st
import pickle
import os
import pandas as pd

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(
    page_title="🎬 AI Movie Recommender",
    page_icon="🎥",
    layout="wide"
)

# ---------------- CUSTOM CSS ---------------- #
st.markdown("""
<style>
.main {
    padding: 2rem;
}

.stButton>button {
    width:100%;
    border-radius:10px;
    height:3em;
    font-size:18px;
    font-weight:bold;
}

.movie-card {
    padding:15px;
    border-radius:10px;
    background-color:#262730;
    margin-bottom:10px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- LOAD DATA ---------------- #

BASE_DIR = os.path.dirname(__file__)

MOVIES_PATH = os.path.join(BASE_DIR, 'movies.pkl')
SIMILARITY_PATH = os.path.join(BASE_DIR, 'similarity.pkl')


@st.cache_resource
def load_data():
    try:
        with open(MOVIES_PATH, 'rb') as f:
            movies_dict = pickle.load(f)

        with open(SIMILARITY_PATH, 'rb') as f:
            similarity = pickle.load(f)

        movies = pd.DataFrame(movies_dict)

        return movies, similarity

    except Exception as e:
        st.error(f"Error loading files: {e}")
        return None, None


movies, similarity = load_data()

if movies is None:
    st.stop()


# ---------------- RECOMMENDATION FUNCTION ---------------- #

def recommend(movie_name, n=5):

    try:
        movie_index = movies[movies['title'] == movie_name].index[0]

        distances = similarity[movie_index]

        movie_list = sorted(
            list(enumerate(distances)),
            reverse=True,
            key=lambda x: x[1]
        )[1:n+1]

        recommendations = []

        for movie in movie_list:
            recommendations.append({
                "title": movies.iloc[movie[0]].title,
                "score": round(movie[1] * 100, 2)
            })

        return recommendations

    except IndexError:
        st.warning("Movie not found.")
        return []


# ---------------- SIDEBAR ---------------- #

st.sidebar.header("Settings")

num_recommendations = st.sidebar.slider(
    "Number of Recommendations",
    3,
    15,
    5
)

st.sidebar.markdown("---")
st.sidebar.info(
    "Movie recommendation engine using similarity matching"
)


# ---------------- MAIN UI ---------------- #

st.title("🎬 Movie Recommendation System")
st.markdown(
    "Get personalized movie recommendations instantly."
)

selected_movie = st.selectbox(
    "Search or select a movie",
    movies['title'].values
)

if st.button("Recommend Movies"):

    with st.spinner("Finding great movies for you..."):

        recommendations = recommend(
            selected_movie,
            num_recommendations
        )

    st.subheader("Recommended Movies")

    for i, movie in enumerate(recommendations, 1):

        st.markdown(
            f"""
            <div class='movie-card'>
                <h4>{i}. {movie['title']}</h4>
                <p>Match Score: {movie['score']}%</p>
            </div>
            """,
            unsafe_allow_html=True
        )

# ---------------- FOOTER ---------------- #

st.markdown("---")
st.caption("Built with Streamlit")
