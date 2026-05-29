from os import getenv

def download_arguments(parser):
    parser.add_argument("--pages", type=int, default=1, help="Number of pages to scrape.")
    parser.add_argument("--max-images", type=int, default=None, help="Maximum number of images to download.")
    parser.add_argument("--output-dir", type=str, default="downloaded_images", help="Directory to save images.")
    parser.add_argument("--zip", action="store_true", help="Zip downloaded images.")
    return parser

def upload_arguments(parser):
    parser.add_argument("--bucket", type=str, required=True, help="S3 bucket name.")
    parser.add_argument("--source-dir", type=str, default="downloaded_images", help="Local directory to upload from.")
    parser.add_argument("--prefix", type=str, default="", help="S3 folder prefix.")
    return parser

def download_upload_arguments(parser):
    parser.add_argument("--pages", type=int, default=1, help="Number of pages to scrape.")
    parser.add_argument("--output-dir", type=str, default="downloaded_images", help="Directory to save images.")
    parser.add_argument("--bucket", type=str, required=True, help="S3 bucket name.")
    parser.add_argument("--prefix", type=str, default="", help="S3 folder prefix.")
    return parser