import boto3
import requests
import gzip
import shutil
import os
from datetime import datetime, timedelta

BUCKET = "open-source-pulse-raw-imasha"
PREFIX = "gharchive/raw"
START = datetime(2026, 1, 1, 0)
HOURS = 24  # one full day to start

s3 = boto3.client("s3", region_name="us-east-1")


def download_and_upload(dt: datetime):
    filename = dt.strftime(
        "%Y-%m-%d-%-H") if os.name != "nt" else f"{dt.strftime('%Y-%m-%d')}-{dt.hour}"
    url = f"https://data.gharchive.org/{filename}.json.gz"
    local_gz = f"{filename}.json.gz"
    s3_key = f"{PREFIX}/{dt.strftime('%Y/%m/%d')}/{local_gz}"

    print(f"Downloading {url} ...")
    r = requests.get(url, stream=True, timeout=60)
    if r.status_code != 200:
        print(f"  Skipped — HTTP {r.status_code}")
        return

    with open(local_gz, "wb") as f:
        shutil.copyfileobj(r.raw, f)

    print(f"  Uploading to s3://{BUCKET}/{s3_key} ...")
    s3.upload_file(local_gz, BUCKET, s3_key)
    os.remove(local_gz)
    print(f"  Done.")


for i in range(HOURS):
    download_and_upload(START + timedelta(hours=i))

print("\nIngestion complete.")
