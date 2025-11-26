from helpers import s3_utils, ETL

def lambda_handler(event, _):
    print("Welcome to the TEST!\nEvent Data:", event, "\n")

    # Download file from S3
    bucket = "data-sources"
    prefix = "movie_data"
    filename = "complete.csv"
    local_dir = "/tmp/downloads"
    local_path = s3_utils.s3_file_download(bucket, prefix, filename, local_dir)

    # Load data
    data = ETL.load_files([local_path])
    movie_data = data["complete"]

    print(f"There are {len(movie_data)} rows in the data.")

    # Filter data based on event
    # Return list of movies

    return ["Here's", "some", "movies", "for ya!"]
