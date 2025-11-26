import json
import os
import pandas as pd


def load_files(files):

    data = {}
    for each_path in files:
        filename = os.path.basename(each_path).split(".")[0]
        df = pd.read_csv(each_path)
        files[filename] = df

    return data


def extract(data_path):
    files = os.listdir(data_path)

    movies = pd.read_csv(os.path.join(data_path, files[0]))
    tags = pd.read_csv(os.path.join(data_path, files[2]))

    return movies, tags


def transform(movies, tags):
    movies.loc[:, "year"] = movies["title"].str.extract(r"\((\d*)\)")
    movies.dropna(subset=["year"], inplace=True)
    movies.loc[:, "genres"] = movies["genres"].str.lower()

    tags.drop(columns=["userId", "timestamp"], inplace=True)
    tags.loc[:, "tag"] = tags.groupby("movieId")["tag"].transform(lambda x: ",".join(x.str.lower()))
    tags.drop_duplicates(inplace=True)

    return movies, tags


def load(movies, tags, output_dir):
    os.makedirs(output_dir, exist_ok=True)

    movies.to_csv(os.path.join(output_dir, "movies.csv"), index=False)
    tags.to_csv(os.path.join(output_dir, "tags.csv"), index=False)

    merged_df = pd.merge(movies, tags, how="left", on="movieId")
    merged_df.to_csv(os.path.join(output_dir, "complete.csv"), index=False)


def handler(event):
    movies, tags = extract(event["source"])
    movies_transformed, tags_transformed = transform(movies, tags)
    load(movies_transformed, tags_transformed, event["store"])

    return 0
