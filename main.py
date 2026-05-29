import logging
import argparse
from botocore.exceptions import ClientError
from auth import init_s3
from my_args import download_arguments, upload_arguments, download_upload_arguments
from scraper.download import run_download
from s3.upload import upload_to_s3

logging.basicConfig(level=logging.INFO, format='%(message)s')


def setup_parser():
    parser = argparse.ArgumentParser(
        description="Myauto image scraper and S3 uploader.",
        prog="main.py"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.title = "commands"

    download_parser = subparsers.add_parser("download", help="Download images from myauto.ge.")
    download_arguments(download_parser)

    upload_parser = subparsers.add_parser("upload", help="Upload images to S3.")
    upload_arguments(upload_parser)

    both_parser = subparsers.add_parser("download-upload", help="Download images and upload to S3 in one step.")
    download_upload_arguments(both_parser)

    return parser


def main():
    s3_client = init_s3()
    parser = setup_parser()
    args = parser.parse_args()

    try:
        if args.command == "download":
            run_download(args)
        elif args.command == "upload":
            upload_to_s3(s3_client, args.source_dir, args.bucket, args.prefix)
        elif args.command == "download-upload":
            run_download(args)
            upload_to_s3(s3_client, args.output_dir, args.bucket, args.prefix)
    except ClientError as e:
        logging.error(f"AWS Error: {e}")
    except Exception as e:
        logging.error(f"Unexpected error: {e}")


if __name_c_ == "__main__":
    main()