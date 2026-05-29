import asyncio
import aiohttp
import os
import zipfile

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3",
}


def auto_page_n(nth_page):
    return f"https://api2.myauto.ge/ka/products?TypeID=0&ForRent=&Mans=&CurrencyID=3&MileageType=1&Page={nth_page}"


async def download_image(session, url, save_directory):
    try:
        async with session.get(url) as response:
            response.raise_for_status()
            filename = os.path.basename(url)
            save_path = os.path.join(save_directory, filename)
            with open(save_path, "wb") as file:
                while True:
                    chunk = await response.content.read(1024)
                    if not chunk:
                        break
                    file.write(chunk)
            print(f"Downloaded: {filename}")
    except aiohttp.ClientError as e:
        print(f"Error downloading {url}: {e}")


async def scrape_and_download(pages, output_dir, max_images=None):
    image_urls = []

    async with aiohttp.ClientSession(headers=headers) as session:
        for page_n in range(pages):
            response = await session.get(auto_page_n(page_n))
            response.raise_for_status()
            data = await response.json()

            for item in data["data"]["items"]:
                car_id = item["car_id"]
                photo = item["photo"]
                picn = item["pic_number"]
                for i in range(1, picn + 1):
                    url = f"https://static.my.ge/myauto/photos/{photo}/large/{car_id}_{i}.jpg"
                    image_urls.append(url)
                    if max_images and len(image_urls) >= max_images:
                        break
                if max_images and len(image_urls) >= max_images:
                    break
            if max_images and len(image_urls) >= max_images:
                break

    os.makedirs(output_dir, exist_ok=True)

    async with aiohttp.ClientSession() as session:
        tasks = [asyncio.ensure_future(download_image(session, url, output_dir)) for url in image_urls]
        await asyncio.gather(*tasks)

    total = sum(
    1 for _, _, files in os.walk(output_dir)
    for f in files
    if f != ".DS_Store"
    )   
    print(f"Total downloaded: {total} images")


def run_download(args):
    max_images = getattr(args, "max_images", None)
    asyncio.run(scrape_and_download(args.pages, args.output_dir, max_images))

    if hasattr(args, "zip") and args.zip:
        zip_filename = f"{args.output_dir}.zip"
        with zipfile.ZipFile(zip_filename, "w") as zip_file:
            for root, _, files in os.walk(args.output_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    zip_file.write(file_path, arcname=file)
        print(f"Zipped to {zip_filename}")