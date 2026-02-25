import os
import shutil

def rename_and_move_images(input_directory, output_directory):
    """
    Renames all image files in the input directory to T1.jpg, T2.jpg, and so on,
    preserving the original extension, and moves them to a new output directory.

    Args:
        input_directory (str): The path to the directory containing the images.
        output_directory (str): The path to the directory where the renamed images will be moved.
    """
    image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp']
    image_files = []

    # Create the output directory if it doesn't exist
    os.makedirs(output_directory, exist_ok=True)
    print(f"Created output directory: '{output_directory}'")

    # Identify all image files in the input directory
    for filename in os.listdir(input_directory):
        name, ext = os.path.splitext(filename)
        if ext.lower() in image_extensions:
            image_files.append((filename, ext))

    # Sort the image files to ensure a consistent renaming order (optional)
    image_files.sort()

    total_images = len(image_files)
    print(f"Found {total_images} image files in '{input_directory}'.")

    # Rename and move the image files
    for i, (old_name, ext) in enumerate(image_files):
        new_name = f"T{i+1}{ext}"
        old_path = os.path.join(input_directory, old_name)
        new_path = os.path.join(output_directory, new_name)

        try:
            shutil.move(old_path, new_path)
            print(f"Renamed '{old_name}' to '{new_name}' and moved to '{output_directory}'")
        except OSError as e:
            print(f"Error processing '{old_name}': {e}")

    print("Image renaming and moving process complete.")

if __name__ == "__main__":
    input_folder = "images_input"
    new_folder = "renamed_images"  # You can change this to your desired output folder name

    # Check if the input folder exists
    if not os.path.isdir(input_folder):
        print(f"Error: Input folder '{input_folder}' not found.")
    else:
        rename_and_move_images(input_folder, new_folder)
