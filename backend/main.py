from fastapi import FastAPI
import pandas as pd
from pathlib import Path

app = FastAPI()

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "movielens" / "dataset"

movies_df = pd.read_csv(DATA_PATH / "movies.csv")

ratings_df = pd.read_csv(DATA_PATH / "ratings.csv")

links_df = pd.read_csv(DATA_PATH / "links.csv")
links_df = links_df[["movieId", "tmdbId"]]

avg_ratings = (
    ratings_df.groupby("movieId")["rating"]
    .agg(["mean", "count"])
    .reset_index()
    .rename(columns={"mean": "avg_rating", "count": "rating_count"})
)

movies_with_ratings = movies_df.merge(avg_ratings, on="movieId", how="left")
movies_with_ratings = movies_with_ratings.merge(links_df, on="movieId", how="left")

movies_with_ratings["avg_rating"] = movies_with_ratings["avg_rating"].fillna(0)
movies_with_ratings["rating_count"] = movies_with_ratings["rating_count"].fillna(0)
movies_with_ratings["tmdbId"] = movies_with_ratings["tmdbId"].fillna(0).astype(int)

@app.get("/")
def root():
    return {"message": "Backend is running"}

@app.get("/movies")
def get_movies():
    movies_list = movies_with_ratings.head(20).to_dict(orient="records")

    return movies_list
