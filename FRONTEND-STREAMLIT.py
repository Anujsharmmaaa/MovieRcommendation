import streamlit as st
import pickle
import os
import pandas as pd

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    
    recommend_movies = []
    for i in movies_list:
        
        recommend_movies.append(movies.iloc[i[0]].title)
        
    return recommend_movies

BASE_DIR = os.path.dirname(__file__)

movies_path = os.path.join(BASE_DIR, 'movies.pkl')        # <-- change if needed
similarity_path = os.path.join(BASE_DIR, 'similarity.pkl')

movies_dict = pickle.load(open(movies_path, 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open(similarity_path, 'rb'))

st.title('Movie Recommender System')

selected_movie_name = st.selectbox("Select a movie", movies['title'].values)

if st.button('Recommend'):
    recommendations = recommend(selected_movie_name)
    for i in recommendations:
        st.write(i)