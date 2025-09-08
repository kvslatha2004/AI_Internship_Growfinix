# image_filter.py
# Task 3: Create a Basic Image Filter App (console-based, no GUI)
# Requires: pip install opencv-python

import os
import cv2

def main():
    # Ask for image path (file can be in this same folder; then just type the filename)
    image_path = input("Enter the image file name or full path (e.g., input.jpg): ").strip()

    # Load image
    img = cv2.imread(image_path)
    if img is None:
        print("Error: Could not read the image. Check the name/path and try again.")
        return

    # Ask which filter to apply
    print("\nChoose a filter to apply:")
    print("1. Grayscale")
    print("2. Gaussian Blur (15x15)")
    choice = input("Enter 1 or 2: ").strip()

    # Apply filter
    if choice == "1":
        filtered = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        default_out = "output_gray.jpg"
        print("Applied: Grayscale")
    elif choice == "2":
        filtered = cv2.GaussianBlur(img, (15, 15), 0)
        default_out = "output_blur.jpg"
        print("Applied: Gaussian Blur")
    else:
        print("Invalid choice. Exiting.")
        return

    # Ask for output name (press Enter to use default)
    out_name = input(f"Enter output file name (default: {default_out}): ").strip()
    if not out_name:
        out_name = default_out

    # Ensure the extension is an image type
    valid_exts = (".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".webp")
    if not out_name.lower().endswith(valid_exts):
        out_name += ".jpg"

    # Save output to current folder
    out_path = os.path.join(os.getcwd(), out_name)
    ok = cv2.imwrite(out_path, filtered)

    if ok:
        print(f"✅ Saved: {out_path}")
    else:
        print("⚠️  Failed to save the image. Check permissions or filename and try again.")

if __name__ == "__main__":
    main()
