# import streamlit as st
# import pandas as pd
# import pickle
# import requests


# def recommend(movie):
#     movie_index=movies[movies['title']==movie].index[0]
#     distances=similarity[movie_index]
#     movies_list=sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]
#     recommended_movies=[]
#     recommended_movie_posters=[]
#     for i in movies_list:
#         movie_id=movies.iloc[i[0]].movie_id
#         #fetch the movie poster
#         recommended_movies.append(movies.iloc[i[0]].title)
#         #fetch poster from api
#         recommended_movie_posters.append(fetch_poster(movies.iloc[i[0]].movie_id))
#     return recommended_movies,recommended_movie_posters

# # def fetch_poster(movie_id):
# #     # api key dalani hai idhar
# #     response=requests.get('https://api.themoviedb.org/3/movie/{}?api_key=fc9696b1b0db6335cc7ea67dad4e093c&language=en-US'.format(movie_id))
# #     data=response.json()
# #     return "https://image.tmdb.org/t/p/w500/"+data['poster_path']

# def fetch_poster(movie_id):
#     url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=fc9696b1b0db6335cc7ea67dad4e093c&language=en-US"
#     try:
#         response = requests.get(url, timeout=5)  # ⬅️ Add timeout (5 seconds)
#         response.raise_for_status()  # Raise an error for 4xx/5xx responses
#         data = response.json()
#         return "https://image.tmdb.org/t/p/w500/" + data["poster_path"]
#     except requests.exceptions.Timeout:
#         print("⏳ Request timed out. Try again later.")
#         return None
#     except requests.exceptions.RequestException as e:
#         print("⚠️ Request failed:", e)
#         return None




# movies_dict=pickle.load(open('movies_dict.pkl','rb'))
# movies=pd.DataFrame(movies_dict)

# similarity=pickle.load(open('similarity.pkl','rb'))


# st.title('Movie Recommender System')
# selected_movie_name=st.selectbox(
#     'Select or Search the movie', movies['title'].values)

# if st.button('Recommend'):
#     name,posters=recommend(selected_movie_name)
#     col1, col2, col3, col4, col5 = st.columns(5)
#     with col1:
#         st.text(name[0])
#         st.image(posters[0])
#     with col2:
#         st.text(name[1])
#         st.image(posters[1])
#     with col3:
#         st.text(name[2])
#         st.image(posters[2])
#     with col4:
#         st.text(name[3])
#         st.image(posters[3])
#     with col5:
#         st.text(name[4])
#         st.image(posters[4])
    


# ### abhi sirf ek kaam hai abhi idhar movie recommendate kiye hai 
# #uske poster bhi dikhane chaiye
# ###ho gaya bhai





















# import streamlit as st
# import pandas as pd
# import pickle
# import random

# # -------------------- Load Data --------------------
# movies_dict = pickle.load(open("movies_dict.pkl", "rb"))
# movies = pd.DataFrame(movies_dict)
# similarity = pickle.load(open("similarity.pkl", "rb"))

# # -------------------- Recommendation Function --------------------
# def recommend(movie):
#     movie_index = movies[movies["title"] == movie].index[0]
#     distances = similarity[movie_index]
#     movies_list = sorted(list(enumerate(distances)),
#                          reverse=True, key=lambda x: x[1])[1:6]
#     recommended_movies = [movies.iloc[i[0]].title for i in movies_list]
#     return recommended_movies

# # -------------------- Sidebar Navigation --------------------
# st.sidebar.title("🎬 Movie Recommender")
# st.sidebar.info("Select a page to navigate")
# page = st.sidebar.radio("Navigate", ["Home", "Profile", "About"])

# # -------------------- Home Page --------------------
# if page == "Home":
#     st.title("🍿 Welcome to Movie Recommender!")
#     st.write("Pick a movie you love, and discover 5 similar movies you might enjoy!")

#     selected_movie_name = st.selectbox(
#         "🔍 Search or select a movie",
#         movies["title"].values,
#         index=0
#     )

#     # Recommend Button
#     if st.button("🎯 Recommend"):
#         names = recommend(selected_movie_name)
#         st.subheader("🎬 Recommended Movies for You:")
#         for idx, name in enumerate(names, start=1):
#             st.write(f"🎥 {idx}. {name}")

#     # Surprise Me Button
#     if st.button("🎲 Surprise Me!"):
#         random_movie = random.choice(movies["title"].values)
#         names = recommend(random_movie)
#         st.subheader(f"🎉 Random Movie Selected: {random_movie}")
#         st.write("Here are 5 similar movies you might like:")
#         for idx, name in enumerate(names, start=1):
#             st.write(f"🍿 {idx}. {name}")

# # -------------------- Profile Page --------------------
# elif page == "Profile":
#     st.title("👤 Profile")
#     st.markdown("""
# **Developer:** Your Name  
# **Project:** Movie Recommendation System  
# **Tech Stack:** Streamlit, Python, Machine Learning  

# > "Exploring movies one recommendation at a time."
# """)
#     st.info("This app suggests movies similar to the one you like!")

# # -------------------- About Page --------------------
# elif page == "About":
#     st.title("ℹ️ About")
#     st.markdown("""
# This Movie Recommender System uses **content-based filtering**.  
# It compares movie features and suggests the most similar titles.

# **How to use:**
# 1. Select a movie from the dropdown.
# 2. Click **Recommend** to see similar movies.
# 3. Or click **Surprise Me** for random suggestions.

# **Built with:**
# - Python & Pandas
# - Scikit-learn
# - Streamlit

# Enjoy exploring new movies! 🍿
# """)















# import streamlit as st
# import pandas as pd
# import pickle
# import random

# # -------------------- Load Data --------------------
# movies_dict = pickle.load(open("movies_dict.pkl", "rb"))
# movi=pd.read_csv('tmdb_5000_movies.csv')
# movies = pd.DataFrame(movi)
# similarity = pickle.load(open("similarity.pkl", "rb"))

# # -------------------- Recommendation Function --------------------
# def recommend(movie):
#     movie_index = movies[movies["title"] == movie].index[0]
#     distances = similarity[movie_index]
#     movies_list = sorted(list(enumerate(distances)),
#                          reverse=True, key=lambda x: x[1])[1:6]
#     recommended_movies = [movies.iloc[i[0]].title for i in movies_list]
#     return recommended_movies

# # -------------------- Sidebar Navigation --------------------
# st.sidebar.title("🎬 Movie Recommender")
# st.sidebar.write("Select a page to navigate")
# page = st.sidebar.radio("Navigate", ["Home", "Profile", "About"])

# # -------------------- Home Page --------------------
# if page == "Home":
#     st.title("🍿 Welcome to Movie Recommender!")
#     st.write("Discover movies you’ll love! Pick a movie or let us surprise you.")

#     # --- Top Trending Movies ---
#     st.markdown("### 🔥 Top Trending Movies")
#     trending_movies = random.sample(list(movies["title"].values), 5)
#     for idx, name in enumerate(trending_movies, start=1):
#         st.write(f"🎬 {idx}. {name}")

#     st.markdown("---")  # Separator

#     # --- Movie Selection for Recommendations ---
#     selected_movie_name = st.selectbox(
#         "🔍 Search or select a movie",
#         movies["title"].values,
#         index=0
#     )

#     # Recommend Button
# if st.button("🎯 Recommend"):
#     names = recommend(selected_movie_name)
#     st.markdown(f"### 🎥 Recommended Movies Similar to **{selected_movie_name}**")
    
#     for idx, name in enumerate(names, start=1):
#         # Display movie title with emoji
#         st.write(f"🍿 {idx}. {name}")
        
#         # Fetch overview from dataset
#         overview_text = movies[movies['title'] == name]['overview'].values[0]
        
#         # Expander for full overview
#         with st.expander("📖 Read Overview"):
#             st.write(overview_text)

# # Surprise Me Button
# if st.button("🎲 Surprise Me!"):
#     random_movie = random.choice(movies["title"].values)
#     names = recommend(random_movie)
#     st.markdown(f"### 🎉 Random Movie Selected: **{random_movie}**")
#     st.write("Here are 5 similar movies you might like:")

#     for idx, name in enumerate(names, start=1):
#         st.write(f"🎥 {idx}. {name}")
#         overview_text = movies[movies['title'] == name]['overview'].values[0]
#         with st.expander("📖 Read Overview"):
#             st.write(overview_text)

# # -------------------- Profile Page --------------------
# elif page == "Profile":
#     st.title("👤 Profile")
#     st.markdown("""
# **Developer:** Your Name  
# **Project:** Movie Recommendation System  
# **Tech Stack:** Streamlit, Python, Machine Learning  

# > "Exploring movies one recommendation at a time."
# """)
#     st.info("This app suggests movies similar to the one you like!")

# # -------------------- About Page --------------------
# elif page == "About":
#     st.title("ℹ️ About")
#     st.markdown("""
# This Movie Recommender System uses **content-based filtering**.  
# It compares movie features and suggests the most similar titles.

# **How to use:**
# 1. Select a movie from the dropdown.
# 2. Click **Recommend** to see similar movies.
# 3. Or click **Surprise Me** for random suggestions.

# **Built with:**
# - Python & Pandas
# - Scikit-learn
# - Streamlit

# Enjoy exploring new movies! 🍿
# """)

















import streamlit as st
import pandas as pd
import pickle
import random

# -------------------- Load Data --------------------
movies_dict = pickle.load(open("movies_dict.pkl", "rb"))
movi = pd.read_csv('tmdb_5000_movies.csv')
movies = pd.DataFrame(movi)
similarity = pickle.load(open("similarity.pkl", "rb"))

# -------------------- Page Config --------------------
st.set_page_config(page_title="Movie Recommender", page_icon="🎬", layout="wide")

# -------------------- Popcorn Cursor --------------------
st.markdown(
    """
    <style>
    /* Popcorn cursor for entire app */
    .stApp {
        cursor: url('data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMzIiIGhlaWdodD0iMzIiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI+PHRleHQgeD0iMCIgeT0iMjQi font-size="24">🍿</text></svg>') 16 16, auto;
    }

    /* Popcorn cursor for buttons and expanders */
    .stButton>button, .stExpanderHeader {
        cursor: url('data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMzIiIGhlaWdodD0iMzIiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI+PHRleHQgeD0iMCIgeT0iMjQi font-size="24">🍿</text></svg>') 16 16, pointer;
    }
    </style>
    """, unsafe_allow_html=True
)

# -------------------- Recommendation Function --------------------
def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)),
                         reverse=True, key=lambda x: x[1])[1:6]
    recommended_movies = [movies.iloc[i[0]].title for i in movies_list]
    return recommended_movies

# -------------------- Sidebar Navigation --------------------
st.sidebar.title("🎬 Movie Recommender")
st.sidebar.write("Select a page to navigate")
page = st.sidebar.radio("Navigate", ["Home", "Profile", "About"])

# -------------------- Home Page --------------------
if page == "Home":
    st.title("🍿 Welcome to Movie Recommender!")
    st.write("Discover movies you’ll love! Pick a movie or let us surprise you.")

    # --- Top Trending Movies ---
    st.markdown("### 🔥 Top Trending Movies")

# Store trending movies in session_state to persist across reruns
    if "trending_movies" not in st.session_state:
             st.session_state.trending_movies = random.sample(list(movies["title"].values), 5)

    for idx, name in enumerate(st.session_state.trending_movies, start=1):
            st.write(f"🎬 {idx}. {name}")


    st.markdown("---")  # Separator

    # --- Movie Selection ---
    selected_movie_name = st.selectbox(
        "🔍 Search or select a movie",
        movies["title"].values,
        index=0
    )

    # Recommend Button
    if st.button("🎯 Recommend"):
        names = recommend(selected_movie_name)
        st.markdown(f"### 🎥 Recommended Movies Similar to **{selected_movie_name}**")
        for idx, name in enumerate(names, start=1):
            st.write(f"🍿 {idx}. {name}")
            overview_text = movies[movies['title'] == name]['overview'].values[0]
            with st.expander("📖 Read Overview"):
                st.write(overview_text)

    # Surprise Me Button
    if st.button("🎲 Surprise Me!"):
        random_movie = random.choice(movies["title"].values)
        names = recommend(random_movie)
        st.markdown(f"### 🎉 Random Movie Selected: **{random_movie}**")
        st.write("Here are 5 similar movies you might like:")
        for idx, name in enumerate(names, start=1):
            st.write(f"🎥 {idx}. {name}")
            overview_text = movies[movies['title'] == name]['overview'].values[0]
            with st.expander("📖 Read Overview"):
                st.write(overview_text)

# -------------------- Profile Page --------------------
elif page == "Profile":
    st.title("👤 Profile")
    
    # --- Header with Image and Name ---
    col1, col2 = st.columns([1, 3])
    
    with col1:
        st.image("image.png")  # Your avatar or logo
    
    with col2:
        st.markdown("""
        ## Mod Deore
        **Developer & Movie Enthusiast**  
        Passionate about building interactive movie recommendation apps.
        """)
    
    st.markdown("---")
    
    # --- Project Info ---
    st.subheader("📌 Project Info")
    st.markdown("""
    **Movie Recommendation System**  
    - Suggests movies similar to the one you like  
    - Content-based filtering using movie features  
    - Built with Streamlit, Python, and Scikit-learn
    """)
    
    # --- Tech Stack ---
    st.subheader("🛠️ Tech Stack")
    st.markdown("""
    - **Python**: pandas, numpy, scikit-learn  
    - **Web App**: Streamlit  
    - **Dataset**: TMDB 5000 Movies Dataset  
    - **Visualization**: matplotlib, seaborn (optional)
    """)
    
    # --- Contact Info ---
    st.subheader("📫 Contact")
    st.markdown("""
    - **GitHub**: [GitHub Profile](https://github.com/moddeore/)  
    - **LinkedIn**: [Linkedin Profile](https://www.linkedin.com/in/mod-deore-836504345?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app)  
    - **Email**: moddeore2006@gmail.com
    """)
    
    # --- Fun Quote ---
    st.markdown("---")
    st.info("“Exploring movies one recommendation at a time! 🍿")


# -------------------- About Page --------------------
elif page == "About":
    st.title("🎬 About Movie Recommender System")

# Subheader
    st.subheader("Your personal guide to discovering movies!")

# Description
    st.write("""
This app helps you find movies you will love. Simply select your favorite movie, 
and our recommendation system will suggest similar movies based on genre, 
ratings, and popularity. 
""")

# Features
    st.write("### Features:")
    st.markdown("""
- ⭐ Get personalized movie recommendations
- 🎥 View movie posters and details
- 🔥 Discover trending movies
- 📊 Explore movies by genre and ratings
""")

