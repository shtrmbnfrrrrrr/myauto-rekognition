# myauto-rekognition

A CLI tool that scrapes car images from myauto.ge, uploads them to AWS S3, and automatically analyzes them with AWS Rekognition via a Lambda function. Results are stored in DynamoDB.

## Requirements

- Python 3.10+
- AWS account with programmatic access

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
poetry install
```

Create a `.env` file in the root:

```env
aws_access_key_id=YOUR_KEY
aws_secret_access_key=YOUR_SECRET
aws_session_token=YOUR_TOKEN
aws_region_name=us-west-2
```

## Usage

### Download images from myauto.ge

```bash
python main.py download --pages 1
```

Limit the number of images:

```bash
python main.py download --pages 1 --max-images 10
```

Save to a custom folder:

```bash
python main.py download --pages 1 --output-dir my_images
```

Download and zip:

```bash
python main.py download --pages 1 --zip
```

### Upload images to S3

```bash
python main.py upload --bucket your-bucket-name --source-dir downloaded_images
```

With a folder prefix:

```bash
python main.py upload --bucket your-bucket-name --source-dir downloaded_images --prefix cars/
```

### Download and upload in one step

```bash
python main.py download-upload --pages 1 --bucket your-bucket-name
```

With image limit:

```bash
python main.py download-upload --pages 1 --max-images 20 --bucket your-bucket-name
```

## Lambda

The Lambda function (`lambda/handler.py`) triggers automatically on every S3 upload. It sends each image to AWS Rekognition and stores the detected labels in DynamoDB.

### Deploy with Serverless Framework

Serverless Framework requires Node.js installed locally — it is only used as a deployment tool and is not part of the project itself.

```bash
npm install -g serverless@3
serverless deploy
```

### DynamoDB table

Table name: `rekogintionAnalysesDB`  
Partition key: `image_key` (String)

Each record contains the image key, bucket name, detected labels with confidence scores, and the timestamp of analysis.

## How it works

1. CLI downloads car images from myauto.ge
2. Images are uploaded to S3
3. S3 upload triggers the Lambda function
4. Lambda sends each image to AWS Rekognition
5. Rekognition returns detected labels (e.g. Car, Wheel, Road)
6. Results are stored in DynamoDB
