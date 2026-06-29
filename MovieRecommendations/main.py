import csv
import json
import os
import random
from pathlib import Path
import tkinter as tk
from tkinter import messagebox
import urllib.parse
import urllib.request


def load_movies(csv_file):
    with open(csv_file, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


GENRE_ALIASES = {
    "horror": ["horror"],
    "comedy": ["comedy"],
    "action": ["action"],
    "kids": ["kids", "family"],
    "adventure": ["adventure"],
    "thriller": ["thriller"],
    "crime": ["crime"],
    "documentary": ["documentary"],
    "drama": ["drama"],
    "family": ["family"],
    "fantasy": ["fantasy"],
    "mystery": ["mystery"],
    "romance": ["romance"],
    "sci-fi": ["sci-fi", "science fiction", "scifi"],
    "sport": ["sport", "sports"],
}


def normalize_genre(genre):
    return genre.strip().lower()


def genre_matches(genre, movie_genre):
    if not genre or not movie_genre:
        return False

    requested = normalize_genre(genre)
    available = normalize_genre(movie_genre)

    if requested in GENRE_ALIASES:
        accepted = [alias.lower() for alias in GENRE_ALIASES[requested]]
    else:
        accepted = [requested]

    return available in accepted or available.replace("-", "") in accepted or any(
        alias in available for alias in accepted
    )


def is_probably_genre_name(title):
    if not title:
        return True

    normalized = normalize_genre(title)
    blocked_names = {
        "horror",
        "comedy",
        "action",
        "adventure",
        "thriller",
        "crime",
        "documentary",
        "drama",
        "family",
        "fantasy",
        "mystery",
        "romance",
        "sci-fi",
        "science fiction",
        "scifi",
        "sport",
        "sports",
        "kids",
    }
    return normalized in blocked_names or normalized.replace("-", "") in blocked_names


def get_recommendation_for_genre(genre, movies):
    matching_movies = [
        movie
        for movie in movies
        if genre_matches(genre, movie["genre"]) and not is_probably_genre_name(movie.get("title", ""))
    ]
    if not matching_movies:
        return None
    return random.choice(matching_movies)["title"]


def extract_titles_from_api_payload(payload):
    if not isinstance(payload, dict):
        return []

    for key in ("results", "searchResults", "items", "Search"):
        results = payload.get(key)
        if isinstance(results, list):
            titles = []
            for item in results:
                if isinstance(item, dict):
                    title = item.get("title") or item.get("titleText") or item.get("name") or item.get("Title")
                    if title:
                        titles.append(title)
            if titles:
                return titles

    return []


def is_movie_result(item):
    if not isinstance(item, dict):
        return False
    return (item.get("Type") or "").lower() == "movie"


def matches_requested_genre(payload, genre):
    if not isinstance(payload, dict):
        return False

    genre_field = payload.get("Genre") or payload.get("genre") or ""
    if not genre_field:
        return False

    genres = [item.strip().lower() for item in genre_field.split(",") if item.strip()]
    requested = normalize_genre(genre)

    if requested in GENRE_ALIASES:
        accepted = [alias.lower() for alias in GENRE_ALIASES[requested]]
    else:
        accepted = [requested]

    return any(item in accepted or item.replace("-", "") in accepted or any(alias in item for alias in accepted) for item in genres)


def get_tmdb_api_key():
    return os.getenv("TMDB_API_KEY") or "222bd90b0a872705f01abb8164accb37"


def get_omdb_api_key():
    return os.getenv("OMDB_API_KEY") or os.getenv("MOVIE_API_KEY") or "4eb721d6"


def fetch_tmdb_movies(genre):
    api_key = get_tmdb_api_key()
    if not api_key:
        return []

    genre_id = None
    genres_url = f"https://api.themoviedb.org/3/genre/movie/list?api_key={api_key}&language=en-US"
    try:
        request = urllib.request.Request(genres_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=10) as response:
            payload = json.loads(response.read().decode("utf-8"))
            for item in payload.get("genres", []):
                if normalize_genre(item.get("name", "")) == normalize_genre(genre):
                    genre_id = item.get("id")
                    break
    except Exception:
        genre_id = None

    if genre_id is None:
        return []

    discover_url = (
        f"https://api.themoviedb.org/3/discover/movie?api_key={api_key}&with_genres={genre_id}&language=en-US&sort_by=popularity.desc&page=1"
    )

    try:
        request = urllib.request.Request(discover_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=10) as response:
            payload = json.loads(response.read().decode("utf-8"))
            results = payload.get("results", [])
            return [item.get("title") for item in results if isinstance(item, dict) and item.get("title")]
    except Exception:
        return []


def fetch_omdb_plot(title):
    api_key = get_omdb_api_key()
    if not api_key or not title:
        return ""

    query = urllib.parse.quote(title)
    url = f"http://www.omdbapi.com/?t={query}&apikey={api_key}"
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=10) as response:
            payload = json.loads(response.read().decode("utf-8"))
            return payload.get("Plot", "")
    except Exception:
        return ""


def select_recommendation(genre, movies, tmdb_titles=None):
    if tmdb_titles:
        movie_title = random.choice(tmdb_titles)
        plot = fetch_omdb_plot(movie_title)
        return movie_title, "TMDB", plot
    return get_recommendation_for_genre(genre, movies), "Local CSV", ""


def recommend_movie(genre, movies):
    tmdb_titles = fetch_tmdb_movies(genre)
    return select_recommendation(genre, movies, tmdb_titles=tmdb_titles)


def create_gui():
    csv_file = Path(__file__).with_name("movies.csv")
    movies = load_movies(csv_file)

    root = tk.Tk()
    root.title("Movie Recommendation App")
    root.geometry("760x520")
    root.resizable(False, False)

    title_label = tk.Label(root, text="Pick a movie genre", font=("Arial", 16, "bold"))
    title_label.pack(pady=(16, 10))

    result_var = tk.StringVar(value="Choose a genre to get a movie suggestion.")

    def handle_genre(genre):
        movie, source, plot = recommend_movie(genre, movies)
        if movie:
            if plot:
                result_var.set(f"You should watch: {movie}\nSource: {source}\nDescription: {plot}")
            else:
                result_var.set(f"You should watch: {movie}\nSource: {source}")
        else:
            messagebox.showwarning("Unavailable", "That genre is not available.")

    button_frame = tk.Frame(root)
    button_frame.pack(pady=12, padx=10)

    genres = [
        "horror",
        "comedy",
        "action",
        "kids",
        "adventure",
        "thriller",
        "crime",
        "documentary",
        "drama",
        "family",
        "fantasy",
        "mystery",
        "romance",
        "sci-fi",
        "sport",
    ]

    for index, genre in enumerate(genres):
        tk.Button(
            button_frame,
            text=genre.title(),
            width=12,
            command=lambda genre=genre: handle_genre(genre),
        ).grid(row=index // 3, column=index % 3, padx=6, pady=6)

    info_label = tk.Label(root, text="The app uses TMDB for recommendations and OMDb for descriptions.", font=("Arial", 9))
    info_label.pack(pady=(4, 8))

    result_label = tk.Label(root, textvariable=result_var, wraplength=620, justify="center", font=("Arial", 12))
    result_label.pack(pady=12)

    root.mainloop()


def main():
    create_gui()


if __name__ == "__main__":
    main()
