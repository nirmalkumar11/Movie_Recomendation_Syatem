# 🎬 Aura Cinemas: Movie Recommendation System

A content-based movie recommender with a cinematic web front end. Pick a movie from the dropdown and the app returns the **10 most similar titles**, with posters, ratings, genres and taglines pulled live from the TMDB API.

Built as part of the **MLT (Machine Learning Techniques) Assignment 2**.

---

## 📌 Important Note: Model Files (Google Drive)

> This project uses **two model files**: `movies.pkl` and `similarity.pkl`.
> Because of GitHub's file-size limit (100 MB), they are **not included in this repository**. I uploaded them to Google Drive instead.
>
> 👉 **Drive link:** https://drive.google.com/drive/folders/1D2ec3P5dBB7K-1e5HXfOvdN9GDVNuo2B?usp=sharing

After downloading, place **both files in the same folder as `app.py`** before running the backend.

| File | Size (approx.) | Purpose |
|------|----------------|---------|
| `movies.pkl` | ~3.4 MB | Pandas DataFrame of 4,800 movies with columns `movie_id`, `title`, `Tags` |
| `similarity.pkl` | ~184 MB | 4,800 × 4,800 similarity matrix between all movies |

---

## ✨ Features

- 🔍 Content-based recommendations from a precomputed similarity matrix
- 🏆 "Most Match" hero card plus a grid of other similar movies
- 🖼️ Live posters, IMDB-style rating, release year, genres and tagline from TMDB
- ⚡ Lightweight Flask REST API with CORS enabled
- 🎨 Dark, Netflix-style UI built with Tailwind CSS and Bootstrap

---

## 🧠 How It Works

1. Each movie in `movies.pkl` has a `Tags` string (cast, crew, keywords and other metadata merged into one text field).
2. The tags are vectorised and compared to produce a **movie-to-movie similarity matrix**, saved as `similarity.pkl`.
3. When the user selects a movie, the front end calls the Flask API.
4. The backend finds the movie's row, sorts its similarity scores in descending order, and takes the **top 10 closest movies** (skipping the movie itself).
5. For each result, the backend fetches poster, rating, genres, tagline and release year from **TMDB** using the stored `movie_id`.
6. The front end renders the best match as a hero card and the rest as poster cards.

```
┌────────────┐   GET /recommend?movie_id=<title>   ┌──────────────┐    TMDB API    ┌──────────┐
│  Browser   │ ──────────────────────────────────► │ Flask (app)  │ ─────────────► │   TMDB   │
│ index.html │ ◄────────────────────────────────── │ movies.pkl   │ ◄───────────── │          │
│ script.js  │       JSON: 10 recommendations      │ similarity.pkl│               └──────────┘
└────────────┘                                     └──────────────┘
```

---

## 🗂️ Project Structure

```
MLT_ASSIGN_2/
├── app.py              # Flask backend + recommendation logic
├── index.html          # Front-end page (Aura Cinemas UI)
├── script.js           # Fetches recommendations and renders movie cards
├── style.css           # Custom styles
├── movies.json         # Small sample/helper data
├── requirements.txt    # Python dependencies
├── movies.pkl          # ⬇ Download from Google Drive
└── similarity.pkl      # ⬇ Download from Google Drive
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python, Flask, Flask-CORS |
| Data / ML | Pandas, NumPy, content-based similarity (pickled) |
| Front end | HTML, CSS, JavaScript, Tailwind CSS, Bootstrap 5 |
| External API | [TMDB (The Movie Database)](https://www.themoviedb.org/documentation/api) |

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd MLT_ASSIGN_2
```

### 2. Download the model files

Download `movies.pkl` and `similarity.pkl` from the [Google Drive folder](https://drive.google.com/drive/folders/1D2ec3P5dBB7K-1e5HXfOvdN9GDVNuo2B?usp=sharing) and put them next to `app.py`.

### 3. Create a virtual environment and install dependencies

```bash
python -m venv venv

# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 4. Add your TMDB API key

Get a free key from [themoviedb.org](https://www.themoviedb.org/settings/api) and set it in `app.py`:

```python
API_KEY = "YOUR_TMDB_API_KEY"
```

> 🔐 **Tip:** don't commit your real key to GitHub. Load it from an environment variable instead, for example `API_KEY = os.environ["TMDB_API_KEY"]`.

### 5. Run the backend

```bash
python app.py
```

The API starts at `http://127.0.0.1:5000`.

### 6. Open the front end

Open `index.html` in your browser (or serve it with VS Code Live Server). Choose a movie, click the explore button, and the recommendations will appear.

---

## 🔌 API Reference

### `GET /recommend`

| Parameter | Type | Description |
|-----------|------|-------------|
| `movie_id` | string | The **exact movie title** (case-insensitive), e.g. `Avatar` |

**Example**

```
GET http://127.0.0.1:5000/recommend?movie_id=Avatar
```

**Response**

```json
{
  "input_movie": "Avatar",
  "recommendations": [
    {
      "original_title": "...",
      "overview": "...",
      "poster_path": "https://image.tmdb.org/t/p/w500/...",
      "original_language": "en",
      "tagline": "...",
      "vote_average": 7.3,
      "genres": ["Action", "Adventure"],
      "release_date": "2009"
    }
  ]
}
```

**Errors**

- `400`: `{"error": "movie_id is required"}` if the parameter is missing.

---

## ⚠️ Known Limitations

- Titles must match the dataset exactly. The UI dropdown currently offers a curated list of 15 popular movies.
- Each request makes up to 10 TMDB calls, so response time depends on network speed.
- The front end expects the backend at `http://127.0.0.1:5000`, so run both locally.
- The similarity matrix is large (~184 MB), so the backend takes a moment to start.

---

## 🔮 Future Improvements

- Searchable input covering all 4,800 movies instead of a fixed dropdown
- Cache TMDB responses to speed up repeat searches
- Move the API key to an environment variable / `.env` file
- Deploy the backend and front end online

---

## 🙏 Acknowledgements

- Movie metadata and posters from [TMDB](https://www.themoviedb.org/). *This product uses the TMDB API but is not endorsed or certified by TMDB.*

---

## 👤 Author

**Nirmalkumar V**
B.Tech, Artificial Intelligence and Data Science, Karpagam College of Engineering, Coimbatore
