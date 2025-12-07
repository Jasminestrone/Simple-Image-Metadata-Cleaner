import os
from PIL import Image

SUPPORTED_FORMATS = ('.png', '.jpg', '.jpeg', '.webp', '.tiff', '.bmp')


def clean_metadata(input_path, output_path):
    """
    Strip metadata but keep original format.
    """
    try:
        with Image.open(input_path) as img:
            data = list(img.getdata())
            new_image = Image.new(img.mode, img.size)
            new_image.putdata(data)

            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            new_image.save(output_path)
            print(f" Cleaned: {input_path} -> {output_path}")
    except Exception as e:
        print(f" Skipped {input_path}: {e}")


def convert_to_png(input_path, output_path):
    """
    Convert image to PNG (no special metadata cleaning beyond what Pillow does).
    """
    try:
        with Image.open(input_path) as img:
            # Convert to a sensible mode for PNG
            if img.mode in ("P", "LA", "RGBA", "RGBa"):
                img = img.convert("RGBA")
            else:
                img = img.convert("RGB")

            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            img.save(output_path, format="PNG")
            print(f" Converted to PNG: {input_path} -> {output_path}")
    except Exception as e:
        print(f" Skipped {input_path}: {e}")


def clean_and_convert_to_png(input_path, output_path):
    """
    Strip metadata AND convert to PNG.
    """
    try:
        with Image.open(input_path) as img:
            data = list(img.getdata())
            new_image = Image.new(img.mode, img.size)
            new_image.putdata(data)

            # Convert to PNG-safe mode
            if new_image.mode in ("P", "LA", "RGBA", "RGBa"):
                new_image = new_image.convert("RGBA")
            else:
                new_image = new_image.convert("RGB")

            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            new_image.save(output_path, format="PNG")
            print(f" Cleaned & PNG: {input_path} -> {output_path}")
    except Exception as e:
        print(f" Skipped {input_path}: {e}")


def process_folder(input_folder, output_folder, mode):
    """
    Recursively process images according to the chosen mode.
    mode: 'clean', 'convert_png', or 'clean_convert_png'
    """
    for root, _, files in os.walk(input_folder):
        rel_path = os.path.relpath(root, input_folder)
        dest_root = os.path.join(output_folder, rel_path)

        for file in files:
            if not file.lower().endswith(SUPPORTED_FORMATS):
                continue

            src_path = os.path.join(root, file)
            name, _ext = os.path.splitext(file)

            # Decide output filename based on mode
            if mode == 'clean':
                dest_file = file  # keep original extension
            else:
                dest_file = name + '.png'  # force PNG

            dest_path = os.path.join(dest_root, dest_file)

            if mode == 'clean':
                clean_metadata(src_path, dest_path)
            elif mode == 'convert_png':
                convert_to_png(src_path, dest_path)
            elif mode == 'clean_convert_png':
                clean_and_convert_to_png(src_path, dest_path)


if __name__ == "__main__":
    input_folder = input("Enter the folder path to process: ").strip('"').strip()

    if not os.path.isdir(input_folder):
        print(" Invalid folder path.")
        exit(1)

    print("\nSelect mode:")
    print("  1) Simple clean (strip metadata, keep original formats)")
    print("  2) Convert to PNG (no extra cleaning)")
    print("  3) Clean and convert to PNG (strip metadata and save as PNG)")
    choice = input("Enter 1, 2, or 3: ").strip()

    if choice == '1':
        mode = 'clean'
        suffix = "_cleaned"
    elif choice == '2':
        mode = 'convert_png'
        suffix = "_png"
    elif choice == '3':
        mode = 'clean_convert_png'
        suffix = "_cleaned_png"
    else:
        print(" Invalid choice.")
        exit(1)

    parent_dir = os.path.dirname(input_folder)
    base_name = os.path.basename(input_folder.rstrip(os.sep))
    output_folder = os.path.join(parent_dir, f"{base_name}{suffix}")

    print(f"\n Input folder:  {input_folder}")
    print(f" Output folder: {output_folder}")
    print(f" Mode:          {mode}\n")

    process_folder(input_folder, output_folder, mode)

    print("\n Done!" )
