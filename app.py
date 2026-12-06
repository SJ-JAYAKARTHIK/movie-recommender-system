import streamlit as st
import pickle
import pandas as pd
import requests
similarity=pickle.load(open('similarity.pkl','rb'))
def recommend(movie):
    movie_index=movies[movies["title"]==movie].index[0]
    distances=similarity[movie_index]
    movies_list=sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]
    recommended_movies=[]
    for i in movies_list:
        movie_id=i[0]
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

st.title("Movie recommendation System")
movies_dict=pickle.load(open('movies_dict.pkl','rb'))
movies=pd.DataFrame(movies_dict)
movies_list=movies['title'].values
selected_movie=st.selectbox(
    "Type or select a movie from the dropdown",movies_list)
if st.button('Recommend'):
    recommendations=recommend(selected_movie)
    for i in recommendations:
        st.success(i)