import streamlit as st
import pickle
import pandas as pd
import requests
from streamlit.components.v1 import html

# Function to fetch movie poster
def fetch_poster(movie_id):
    response = requests.get(f'https://api.themoviedb.org/3/movie/{movie_id}?api_key=2e47a13aeb0d7023ec52632cfd1696cf&language=en-US')
    data = response.json()
    return f"https://image.tmdb.org/t/p/w500/{data['poster_path']}" if 'poster_path' in data else None

# Function to recommend movies
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    return [(movies.iloc[i[0]].title, movies.iloc[i[0]].id) for i in movies_list]

# Load data
movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl', 'rb'))

# Custom CSS and JavaScript for advanced animations
custom_css = """
<style>
    :root {
        --primary: #e50914;
        --secondary: #b81d24;
        --dark: #141414;
        --darker: #0c0c0c;
        --light: #f5f5f1;
        --transition: all 0.3s ease;
    }
    
    body {
        background: linear-gradient(135deg, var(--darker), var(--dark));
        color: var(--light);
        font-family: 'Netflix Sans', 'Helvetica Neue', Helvetica, Arial, sans-serif;
        min-height: 100vh;
    }
    
    /* Main container */
    .main {
        background: rgba(20, 20, 20, 0.9);
        border-radius: 16px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5);
        backdrop-filter: blur(8px);
        padding: 2rem;
        margin: 2rem 0;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    /* Header styling */
    .header {
        position: relative;
        text-align: center;
        margin-bottom: 3rem;
        overflow: hidden;
    }
    
    .header h1 {
        font-size: 3.5rem;
        font-weight: 900;
        letter-spacing: 2px;
        text-transform: uppercase;
        background: linear-gradient(45deg, var(--primary), var(--secondary));
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
        text-shadow: 0 2px 5px rgba(0, 0, 0, 0.3);
        margin-bottom: 1rem;
        position: relative;
        display: inline-block;
    }
    
    .header h1::after {
        content: '';
        position: absolute;
        bottom: -8px;
        left: 0;
        width: 100%;
        height: 4px;
        background: linear-gradient(90deg, var(--primary), var(--secondary));
        border-radius: 2px;
        animation: headerUnderline 3s ease-in-out infinite;
    }
    
    @keyframes headerUnderline {
        0% { transform: scaleX(0.5); opacity: 0; }
        50% { transform: scaleX(1); opacity: 1; }
        100% { transform: scaleX(0.5); opacity: 0; }
    }
    
    /* Select box styling */
    .stSelectbox > div {
        background: rgba(30, 30, 30, 0.8) !important;
        border: none !important;
        border-radius: 50px !important;
        padding: 12px 24px !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3) !important;
        transition: var(--transition) !important;
    }
    
    .stSelectbox > div:hover {
        box-shadow: 0 8px 20px rgba(229, 9, 20, 0.3) !important;
        transform: translateY(-2px) !important;
    }
    
    .stSelectbox > div > div > div {
        color: var(--light) !important;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(45deg, var(--primary), var(--secondary)) !important;
        color: white !important;
        border: none !important;
        border-radius: 50px !important;
        padding: 12px 36px !important;
        font-size: 1.2rem !important;
        font-weight: 600 !important;
        letter-spacing: 1px !important;
        text-transform: uppercase !important;
        box-shadow: 0 4px 15px rgba(229, 9, 20, 0.4) !important;
        transition: var(--transition) !important;
        position: relative;
        overflow: hidden;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 8px 25px rgba(229, 9, 20, 0.6) !important;
    }
    
    .stButton > button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
        transition: 0.5s;
    }
    
    .stButton > button:hover::before {
        left: 100%;
    }
    
    /* Recommendations grid styling */
    .recommendations {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
        gap: 2rem;
        margin-top: 3rem;
    }
    
    .movie-card {
        background: rgba(30, 30, 30, 0.7);
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.3);
        transition: var(--transition);
        position: relative;
        cursor: pointer;
    }
    
    .movie-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 15px 30px rgba(229, 9, 20, 0.3);
    }
    
    .movie-card::after {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(to top, rgba(20, 20, 20, 0.9) 10%, transparent 100%);
        z-index: 1;
    }
    
    .movie-poster {
        width: 100%;
        height: 320px;
        object-fit: cover;
        transition: var(--transition);
    }
    
    .movie-card:hover .movie-poster {
        transform: scale(1.05);
    }
    
    .movie-title {
        position: absolute;
        bottom: 0;
        left: 0;
        width: 100%;
        padding: 1rem;
        background: linear-gradient(to top, rgba(20, 20, 20, 0.9), transparent);
        color: white;
        font-weight: 600;
        font-size: 1.1rem;
        z-index: 2;
        transition: var(--transition);
    }
    
    .movie-card:hover .movie-title {
        background: rgba(229, 9, 20, 0.8);
    }
    
    /* Footer styling */
    footer {
        text-align: center;
        margin-top: 4rem;
        padding: 1.5rem;
        font-size: 0.9rem;
        color: rgba(255, 255, 255, 0.6);
        position: relative;
    }
    
    footer::before {
        content: '';
        position: absolute;
        top: 0;
        left: 50%;
        transform: translateX(-50%);
        width: 200px;
        height: 1px;
        background: linear-gradient(90deg, transparent, var(--primary), transparent);
    }
    
    /* Loading animation */
    .loading {
        display: flex;
        justify-content: center;
        align-items: center;
        height: 200px;
    }
    
    .loading-spinner {
        width: 50px;
        height: 50px;
        border: 4px solid rgba(229, 9, 20, 0.3);
        border-radius: 50%;
        border-top: 4px solid var(--primary);
        animation: spin 1s linear infinite;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    /* Responsive adjustments */
    @media (max-width: 768px) {
        .header h1 {
            font-size: 2.5rem;
        }
        
        .recommendations {
            grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
        }
        
        .movie-poster {
            height: 250px;
        }
    }
</style>
"""

# JavaScript for additional interactivity
custom_js = """
<script>
    document.addEventListener('DOMContentLoaded', function() {
        // Add hover effect to movie cards
        const cards = document.querySelectorAll('.movie-card');
        cards.forEach(card => {
            card.addEventListener('mouseenter', function() {
                this.style.transform = 'translateY(-10px)';
                this.style.boxShadow = '0 15px 30px rgba(229, 9, 20, 0.3)';
            });
            
            card.addEventListener('mouseleave', function() {
                this.style.transform = '';
                this.style.boxShadow = '0 5px 15px rgba(0, 0, 0, 0.3)';
            });
        });
    });
</script>
"""

# Set up the Streamlit app
st.set_page_config(
    page_title="CineMatch Pro | Movie Recommender System",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Inject custom CSS and JS
st.markdown(custom_css, unsafe_allow_html=True)
html(custom_js, height=0)

# Main app layout
st.markdown("""
<div class="header">
    <h1>CineMatch Pro</h1>
    <p style="font-size: 1.2rem; opacity: 0.8;">Discover your next favorite movie with AI-powered recommendations</p>
</div>
""", unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="main">', unsafe_allow_html=True)
    
    # Movie selection
    selected_movie = st.selectbox(
        "Search for a movie you enjoy", 
        movies['title'].values,
        help="Type or select a movie to get recommendations based on it"
    )
    
    # Recommendation button
    if st.button('Generate Recommendations', key='recommend_button'):
        with st.spinner('Finding the perfect matches...'):
            recommendations = recommend(selected_movie)
            
            st.markdown("""
            <div class="recommendations">
            """, unsafe_allow_html=True)
            
            cols = st.columns(5)
            for i, (title, movie_id) in enumerate(recommendations):
                with cols[i]:
                    poster_url = fetch_poster(movie_id)
                    st.markdown(f"""
                    <div class="movie-card">
                        <img src="{poster_url if poster_url else 'https://placehold.co/300x450?text=Poster+Not+Available'}" 
                             alt="{title}" class="movie-poster">
                        <div class="movie-title">{title}</div>
                    </div>
                    """, unsafe_allow_html=True)
            
            st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Footer with creator credit
st.markdown("""
<footer>
    Made with ❤️ by Atharva Sunil Gawas | Powered by TMDB API
</footer>
""", unsafe_allow_html=True)
