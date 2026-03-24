import os
from PIL import Image
import pillow_heif

pillow_heif.register_heif_opener()

def batch_convert_heic_to_png(folder_path):
    for file in os.listdir(folder_path):
        if file.lower().endswith(".heic"):
            input_path = os.path.join(folder_path, file)
            output_path = os.path.splitext(input_path)[0] + ".png"

            try:
                with Image.open(input_path) as img:
                    img = img.convert("RGB")
                    img.save(output_path, "PNG", compress_level=0)

                print(f"✅ Converted: {file}")

            except Exception as e:
                print(f"❌ Failed: {file} -> {e}")


# Example usage
batch_convert_heic_to_png("D:\Tani2")