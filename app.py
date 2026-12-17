import pandas as pd
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS

# Load data
movies = pd.read_pickle('movies.pkl')
similarity = pd.read_pickle('similarity.pkl')

# TMDB API
API_KEY = "8265bd1679663a7ea12ac168da84d2e8"
BASE_URL = "https://api.themoviedb.org/3/movie/"

# Flask app
app = Flask(__name__)
# CORS(app, resources={r"/*": {"origins": "*"}})
CORS(app)
app.config['CORS_HEADERS'] = 'Content-Type'

# 🔥 Fetch movie details from TMDB
def fetch_movie_details(movie_id):
    try:
        url = f"{BASE_URL}{movie_id}?api_key={API_KEY}&language=en-US"
        response = requests.get(url)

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
            "genres":genres,
            "release_date": year
        }

    except Exception as e:
        print("TMDB fetch error:", e)
        return None


# 🔍 Recommendation function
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

            # 🔥 Fetch extra data from TMDB
            details = fetch_movie_details(movie_id)

            if details:
                recommendations.append(details)

        return recommendations

    except Exception as e:
        print("Search error:", e)
        return []


# 🌐 API Route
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


# 🚀 Run server
if __name__ == '__main__':
    app.run(debug=True)