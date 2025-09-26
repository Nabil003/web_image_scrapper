# importing libraries

import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# sending the request

url = "https://commons.wikimedia.org/wiki/Main_Page"
response = requests.get(url, verify = False)

# html conversion using BeautifulSoup

html = BeautifulSoup(response.text, "html.parser")

# folder relocation

folder = "images3"

# find the images location

allImages = html.find_all("img")

# Running the loop

for i, img in enumerate(allImages):
    img_url = img.get("src")
    if not img_url:
        continue

# rebuilding image path

    img_url = urljoin(url, img_url)

# reading the file and giving it insertion access

    fileName = os.path.join(folder, f"images{i+1}.jpg")

# try and except method
    try:
        imageResponse=requests.get(img_url)
        imageBinaryData=imageResponse.content
        with open(fileName,"wb") as file:
            file.write(imageBinaryData)
            print(f"Download Success {fileName}")

    except Exception as e:
        print(f"Download Failed {img_url}")

























