# Simple Image Metadata Cleaner

A Python tool to strip metadata from images and optionally convert them to PNG format.

## Features

- **Clean metadata** - Strip EXIF/metadata while preserving original format
- **Convert to PNG** - Convert images to PNG format
- **Clean + Convert** - Strip metadata and convert to PNG in one step

Supports: PNG, JPG, JPEG, WebP, TIFF, BMP

## Requirements

```bash
pip install pillow
```

## Usage

Run the script:

```bash
python cleaner.py
```

Follow the prompts to:
1. Select input folder
2. Choose processing mode (1, 2, or 3)
3. Images are saved to a new folder with `_cleaned`, `_png`, or `_cleaned_png` suffix

## How it works

The script recursively processes all supported images in the input folder and creates a parallel directory structure in the output folder with processed images.
