"""
CodSoft AI Internship - Task 4: Recommendation System

A beginner-friendly content-based movie recommender using TF-IDF and cosine similarity.
Run: python recommendation_system.py
Run: python recommendation_system.py --title "The Dark Knight"
"""

import argparse
from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


DATA_PATH = Path(__file__).parent / "data" / "movies.csv"


def load_movies():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")
    movies = pd.read_csv(DATA_PATH)
    required = {"title", "genres", "overview"}
    if not required.issubset(movies.columns):
        raise ValueError(f"Dataset must contain columns: {', '.join(sorted(required))}")
    movies = movies.dropna(subset=["title"]).copy()
    movies["features"] = (
        movies["genres"].fillna("").astype(str) + " " +
        movies["overview"].fillna("").astype(str)
    )
    return movies


def recommend(title, movies, count=5):
    matches = movies[movies["title"].str.casefold() == title.casefold()]
    if matches.empty:
        suggestions = movies["title"].head(10).tolist()
        raise ValueError(
            f"'{title}' was not found. Try one of these titles: {', '.join(suggestions)}"
        )

    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(movies["features"])
    similarity = cosine_similarity(matrix, matrix)
    index = matches.index[0]
    scores = list(enumerate(similarity[index]))
    scores = sorted(scores, key=lambda item: item[1], reverse=True)

    results = []
    for movie_index, score in scores:
        if movie_index == index:
            continue
        row = movies.iloc[movie_index]
        results.append((row["title"], row["genres"], float(score)))
        if len(results) == count:
            break
    return results


def main():
    parser = argparse.ArgumentParser(description="Recommend movies based on their content.")
    parser.add_argument("--title", help='Movie title, e.g. "The Dark Knight"')
    parser.add_argument("--count", type=int, default=5, help="Number of recommendations")
    args = parser.parse_args()

    try:
        movies = load_movies()
        title = args.title
        if not title:
            print("Available movies:")
            for name in movies["title"].tolist():
                print(f" - {name}")
            title = input("\nEnter a movie you like: ").strip()
        if not title:
            print("Please enter a movie title.")
            return

        results = recommend(title, movies, max(1, min(args.count, 10)))
        print(f"\nMovies recommended for you based on '{title}':\n")
        for number, (name, genres, score) in enumerate(results, start=1):
            print(f"{number}. {name} ({genres})  [similarity: {score:.2f}]")
    except (FileNotFoundError, ValueError) as error:
        print(f"\nError: {error}")


if __name__ == "__main__":
    main()
