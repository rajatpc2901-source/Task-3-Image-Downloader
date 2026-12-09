
# Task 3: Image Downloader Utility

## Project Description
This project is a Python-based Image Downloader Utility. It reads image URLs from a text file, downloads images from the internet, and saves them in a local folder.

The program also handles invalid URLs, HTTP errors, and non-image responses.

## Features
- Reads multiple URLs from `urls.txt`.
- Downloads images using the Python `requests` library.
- Checks HTTP response status.
- Verifies whether the received content is an image.
- Saves downloaded images in the `downloads` folder.
- Handles invalid URLs and failed requests.
- Displays the total number of downloaded images and failed URLs.

## Technologies Used
- Python
- Requests library
- Visual Studio Code

## Project Structure
````text
Task-3-Image-Downloader/

-- main.py
-- urls.txt
-- requirements.txt
-- README.md
-- downloads/
-- screenshots/
````

## Installation

Install the required library using:

```bash
pip install -r requirements.txt
````

## How to Run

1. Add image URLs to `urls.txt`, with one URL per line.
2. Open the project folder in the terminal.
3. Run the following command:

bash
python main.py


4. Downloaded images will be saved in the `downloads` folder.

## Error Handling
The program handles:
- Invalid URLs and connection errors.
- HTTP request errors.
- Non-image responses, such as HTML webpages.

## Output
The program displays download success messages, HTTP status codes, skipped URLs, and final download statistics.

## Author
Rajat Yadav

