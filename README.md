# 🖼️ Python Image Downloader

A robust Python script for downloading images from the internet. Easily fetch multiple images at once, with built-in safety features to handle errors and prevent common issues.

---

## ⚙️ Features

- **Bulk Downloading:** Download multiple images by providing a comma-separated list of URLs.
- **Duplicate Prevention:** Automatically skips images already downloaded to the `Fetched_Images` directory.
- **Input Validation:** Checks the `Content-Type` header to ensure each URL points to a valid image file.
- **Size Limitation:** Skips images larger than 5 MB (based on the `Content-Length` header).
- **Error Handling:** Gracefully manages network issues, invalid URLs, and other problems, providing clear feedback for each failure.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x installed on your system

### Installation

Install the required dependency:

```bash
pip install requests
```

### Usage

1. Save the script to a `.py` file (e.g., `download_images.py`).
2. Run the script from your terminal:

   ```bash
   python download_images.py
   ```

3. When prompted, enter one or more image URLs, separated by commas:

   ```plaintext
   Enter image URLs separated by commas: https://example.com/image1.jpg, https://example.com/image2.png, https://another-site.org/photo.jpeg
   ```

The downloaded images will be saved in a new directory called `Fetched_Images` within the same folder as the script.