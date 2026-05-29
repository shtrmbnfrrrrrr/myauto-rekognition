import os
import logging
from botocore.exceptions import ClientError

def upload_to_s3(s3_client, source_dir, bucket, prefix=""):
    for root, _, files in os.walk(source_dir):
        for file in files:
            if file == ".DS_Store":
                continue
            local_path = os.path.join(root, file)
            relative_path = os.path.relpath(local_path, source_dir)
            s3_key = os.path.join(prefix, relative_path) if prefix else relative_path

            try:
                s3_client.upload_file(local_path, bucket, s3_key)
                logging.info(f"Uploaded: {local_path} → s3://{bucket}/{s3_key}")
            except ClientError as e:
                logging.error(f"Failed to upload {local_path}: {e}")