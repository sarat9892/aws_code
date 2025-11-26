import os
from pathlib import Path
import boto3


def s3_file_download(bucket: str, prefix: str, filename: str, local_dir: str = "/tmp/s3_downloads"):
    session = boto3.Session()
    client = session.Client("s3")

    s3_key = os.path.join(prefix, filename)

    local_path = os.path.join(local_dir, filename)
    os.makedirs(local_dir, exist_ok=True)

    try:
        client.download_file(bucket, s3_key, local_path)
        return True, local_path
    except Exception as err:
        return False, f"Error Occurred: {err}"
