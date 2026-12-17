# import pandas as pd
# import requests
# from flask import Flask, request, jsonify
# from flask_cors import CORS

# # Load data
# movies = pd.read_pickle('movies.pkl')
# similarity = pd.read_pickle('similarity.pkl')

# # TMDB API
# API_KEY = "8265bd1679663a7ea12ac168da84d2e8"
# BASE_URL = "https://api.themoviedb.org/3/movie/"

# # Flask app
# app = Flask(__name__)
# # CORS(app, resources={r"/*": {"origins": "*"}})
# CORS(app)
# app.config['CORS_HEADERS'] = 'Content-Type'

# # 🔥 Fetch movie details from TMDB
# def fetch_movie_details(movie_id):
#     try:
#         url = f"{BASE_URL}{movie_id}?api_key={API_KEY}&language=en-US"
#         response = requests.get(url)

#         if response.status_code != 200:
#             return None

#         data = response.json()
#         genres = [g["name"] for g in data.get("genres", [])]
#         year = data.get("release_date", "")[:4]
#         return {
#             "original_title": data.get("original_title"),
#             "overview": data.get("overview"),
#             "poster_path": f"https://image.tmdb.org/t/p/w500{data.get('poster_path')}" if data.get("poster_path") else None,
#             "original_language": data.get("original_language"),
#             "tagline": data.get("tagline"),
#             "vote_average": data.get("vote_average"),
#             "genres":genres,
#             "release_date": year
#         }

#     except Exception as e:
#         print("TMDB fetch error:", e)
#         return None


# # 🔍 Recommendation function
# def search(name):
#     try:
#         matches = movies[movies['title'].str.lower() == name.lower()]

#         if matches.empty:
#             return []

#         index = matches.index[0]

#         distances = sorted(
#             list(enumerate(similarity[index])),
#             reverse=True,
#             key=lambda x: x[1]
#         )

#         recommendations = []

#         for i in distances[1:11]:
#             movie = movies.iloc[i[0]]

#             movie_id = int(movie['movie_id'])

#             # 🔥 Fetch extra data from TMDB
#             details = fetch_movie_details(movie_id)

#             if details:
#                 recommendations.append(details)

#         return recommendations

#     except Exception as e:
#         print("Search error:", e)
#         return []


# # 🌐 API Route
# @app.route('/recommend', methods=['GET'])
# def recommend():
#     movie_id = request.args.get('movie_id')

#     if not movie_id:
#         return jsonify({"error": "movie_id is required"}), 400

#     results = search(movie_id)

#     return jsonify({
#         "input_movie": movie_id,
#         "recommendations": results
#     })


# # 🚀 Run server
# if __name__ == '__main__':
#     app.run(debug=True)





import os
import pandas as pd
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS

SIMILARITY_PATH = "similarity.pkl"
SIMILARITY_URL = "https://huggingface.co/NanenaneX/movie-recommender-data/resolve/main/similarity.pkl"

def download_similarity():
    if not os.path.exists(SIMILARITY_PATH):
        print("Downloading similarity.pkl from Hugging Face...")
        response = requests.get(SIMILARITY_URL, stream=True)
        response.raise_for_status()
        with open(SIMILARITY_PATH, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
        print("Download complete!")

# Download if missing and load data
download_similarity()
movies = pd.read_pickle('movies.pkl')
similarity = pd.read_pickle(SIMILARITY_PATH)

# TMDB API
API_KEY = "8265bd1679663a7ea12ac168da84d2e8"
BASE_URL = "https://api.themoviedb.org/3/movie/"

# Flask app
app = Flask(__name__)
CORS(app)
app.config['CORS_HEADERS'] = 'Content-Type'

# Fetch movie details from TMDB
def fetch_movie_details(movie_id):
    try:
        url = f"{BASE_URL}{movie_id}?api_key={API_KEY}&language=en-US"
        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            return None

        data = response.json()
        genres = [g["name"] for g in data.get("genres", [])]
        year = data.get("release_date", "")[:4]
        return {
            "original_title": data.get("original_title"),
            "overview": data.get("overview"),
            "poster_path": f"https://image.tmdb.org/t/p/w500{data.get('poster_path')}" if data.get("poster_path") else None,
            "original_language": data.get("original_language"),
            "tagline": data.get("tagline"),
            "vote_average": data.get("vote_average"),
            "genres": genres,
            "release_date": year
        }

    except Exception as e:
        print("TMDB fetch error:", e)
        return None


# Recommendation function
def search(name):
    try:
        matches = movies[movies['title'].str.lower() == name.lower()]

        if matches.empty:
            return []

        index = matches.index[0]

        distances = sorted(
            list(enumerate(similarity[index])),
            reverse=True,
            key=lambda x: x[1]
        )

        recommendations = []

        for i in distances[1:11]:
            movie = movies.iloc[i[0]]
            movie_id = int(movie['movie_id'])

            details = fetch_movie_details(movie_id)
            if details:
                recommendations.append(details)

        return recommendations

    except Exception as e:
        print("Search error:", e)
        return []


# Health check route (useful for hosting platforms)
@app.route('/', methods=['GET'])
def home():
    return jsonify({"status": "Movie Recommendation API is running!"})


# API Route
@app.route('/recommend', methods=['GET'])
def recommend():
    movie_id = request.args.get('movie_id')

    if not movie_id:
        return jsonify({"error": "movie_id is required"}), 400

    results = search(movie_id)

    return jsonify({
        "input_movie": movie_id,
        "recommendations": results
    })


# Run server
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
