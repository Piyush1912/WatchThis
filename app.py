import streamlit as st
import pickle
import pandas as pd
import requests
def fetch_poster(movie_id):
    response=requests.get('https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8'.format(movie_id))
    data=response.json()
    
    return "https://image.tmdb.org/t/p/w1280/" + data['poster_path']
def recommend(selected_movie):
    movie_index=movie[movie['title_x']==selected_movie].index[0]
    distances=similarity[movie_index]
    movies_list=sorted(enumerate(distances),reverse=True,key=lambda x:x[1])[1:6]
    recommended_movies=[]
    
    recommended_movie_poster=[]
    for i in movies_list:
        recommended_movie_poster.append(fetch_poster(movie.iloc[i[0]].id))
        recommended_movies.append(movie.iloc[i[0]].title_x)
    return recommended_movies,recommended_movie_poster
movie_dict=pickle.load(open('movies_dict.pkl','rb'))
movie=pd.DataFrame(movie_dict)
similarity=pickle.load(open('similarity.pkl','rb'))

st.title('Movie recommendation System')
selected_movie_name = st.selectbox(
    "Select a movie for more similar recommendations",
    movie['title_x'].values,
)
if st.button("Recommend"):
    names,posters=recommend(selected_movie_name)
    
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.markdown(f"**{names[0]}**")
        st.image(posters[0],width=150)

    with col2:
        st.markdown(f"**{names[1]}**")
        st.image(posters[1],width=150)

    with col3:
        st.markdown(f"**{names[2]}**")
        st.image(posters[2],width=150)
    with col4:
        st.markdown(f"**{names[3]}**")
        st.image(posters[3],width=150)
    with col5:
        st.markdown(f"**{names[4]}**")
        st.image(posters[4],width=150)