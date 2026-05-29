import boto3
import json
from datetime import datetime

rekognition = boto3.client("rekognition")
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("rekogintionAnalysesDB")

def handler(event, context):
    for record in event["Records"]:
        bucket = record["s3"]["bucket"]["name"]
        key = record["s3"]["object"]["key"]

        print(f"Processing: s3://{bucket}/{key}")

        # Send to Rekognition
        response = rekognition.detect_labels(
            Image={"S3Object": {"Bucket": bucket, "Name": key}},
            MaxLabels=10,
            MinConfidence=75,
        )

        labels = [
            {"Name": label["Name"], "Confidence": str(round(label["Confidence"], 2))}
            for label in response["Labels"]
        ]

        # Store in DynamoDB
        table.put_item(
            Item={
                "image_key": key,
                "bucket": bucket,
                "labels": labels,
                "analyzed_at": datetime.utcnow().isoformat(),
            }
        )

        print(f"Stored {len(labels)} labels for {key}")

    return {"statusCode": 200, "body": json.dumps("Done")}