
# FlipHTML5 Downloader

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/mehmetabak/FlipHTML5-Downloader/blob/main/fliphtml5_downloader_colab.ipynb)

## Purpose

The **FlipHTML5 Downloader** is an advanced Python tool designed to download public pages from FlipHTML5 books and compile them into a single PDF file. It utilizes a **Hybrid Extraction Engine** to bypass modern protections (like WebAssembly/Wasm and LZString encryption) and efficiently handles large books with hundreds of pages.

## Features

- **Hybrid Extraction Engine**: Uses classic fast-fetching for standard books and automatically falls back to a Headless Browser (Playwright) bypass for heavily encrypted (Wasm) books.
- **Smart Path & Format Scanning**: Automatically searches through both `large` and `thumb` directories for multiple image formats (`.webp`, `.jpg`, `.png`).
- **Multi-Language Support**: Fully bilingual command-line interface supporting both English and Turkish.
- **Google Colab Ready**: Integrated `nest_asyncio` to work flawlessly inside Jupyter Notebooks and Google Colab environments.
- **Image Conversion**: Converts downloaded images into standard JPEG format for robust PDF creation.
- **Progress Tracking**: Provides real-time progress updates during image downloads.
- **Flexible Page Range**: Allows specifying a range of pages or defaulting to the entire book.
- **Download Presets**: Choose balanced, fast, or compact settings, or override worker and JPEG quality values.
- **Memory-Aware PDF Creation**: Builds temporary page PDFs in chunks sized against available system memory.
- **Run Logs**: Saves download and page-processing details to `download.log` in the output folder.
- **Corrupt Image Handling**: Reports and excludes invalid images instead of failing the entire PDF.

## Installation

To use this tool, you need to install the required Python libraries and the Playwright browser binaries. Open your terminal and run:

1. **Install Python Libraries:**
```sh
   pip install -r requirements.txt

```

2. **Install Playwright Browsers (Required for Wasm Bypass):**
```sh
playwright install chromium

```



## Usage

1. **Download the Script**: Clone this repository or download the script file.
2. **Run the Script**: Execute the script using Python. You will first be asked to select your language (English / Turkish). Then, you will be prompted to enter the following details:
* **Book ID**: The ID of the FlipHTML5 book (e.g., `ousy/stby`). Use the ID from the direct URL, not a bookcase link.
* **Start Page Number**: The page number where you want to start downloading (leave empty for default: 1).
* **End Page Number**: The page number where you want to stop downloading (leave empty for default: last page).
* **Folder Name**: The folder where images and PDFs will be saved (leave empty to use Book ID).
* **PDF Filename**: The name of the final PDF file (leave empty for default).
* **Skip Existing Files**: Whether to skip downloading images that already exist (y/n).


Example command:
```sh
python fliphtml5_downloader.py --preset balanced
python fliphtml5_downloader.py --preset compact --jpeg-quality 55 --max-workers 4

```

Available presets are `balanced` (8 workers, JPEG quality 85), `fast` (15, 90), and `compact` (4, 60). `--max-workers` accepts values from 1 to 64 and `--jpeg-quality` accepts values from 1 to 95. Presets can be overridden with either option.

The book ID and page identifiers are validated before they are used in request URLs or output paths. Image redirects are accepted only when they remain on `online.fliphtml5.com`. Each run writes an informational log to the selected output folder.


3. **Final PDF**: Once the script finishes, the final PDF will be available in the specified folder.

## Open in Google Colab

You can easily run this tool without any local setup on [Google Colab](https://colab.research.google.com/github/mehmetabak/FlipHTML5-Downloader/blob/main/fliphtml5_downloader_colab.ipynb). The script is already optimized for Colab's asyncio event loops.

## Contributing

Contributions to this project are welcome! If you have any suggestions or improvements, please fork the repository and submit a pull request.

## Testing

Run the unit tests with:

```sh
python -m unittest discover -s tests
```



## Acknowledgments

* [Playwright](https://playwright.dev/python/): For headless browser automation and Wasm decryption bypass.
* [Requests](https://docs.python-requests.org/en/latest/): For handling HTTP requests.
* [Pillow](https://pillow.readthedocs.io/en/stable/): For image processing.
* [TQDM](https://tqdm.github.io/): For progress bars.
* [PyPDF2](https://pythonhosted.org/PyPDF2/): For PDF manipulation.
* [lzstring](https://pypi.org/project/lzstring/): For handling LZString compressed configurations.

## License

This project is licensed under the MIT License - see the [LICENSE](https://www.google.com/search?q=LICENSE) file for details.

