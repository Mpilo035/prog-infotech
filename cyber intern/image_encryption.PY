from PIL import Image
import os

def process_image(image_path, key, output_prefix="processed"):
    """
    Encrypts or decrypts an image using a simple XOR cipher on its pixel values.

    Args:
        image_path (str): The path to the input image file.
        key (int): An integer key for the XOR operation (0-255).
        output_prefix (str): A prefix for the output filename (e.g., "encrypted", "decrypted").
    """
    try:
        img = Image.open("1674762922819.PNG.jpg")
    except FileNotFoundError:
        print(f"Error: Image not found at {image_path}")
        return
    except Exception as e:
        print(f"Error opening image: {e}")
        return

    # Ensure the image is in RGB format for consistent pixel access
    if img.mode != 'RGB':
        img = img.convert('RGB')

    pixels = img.load()
    width, height = img.size

    for i in range(width):
        for j in range(height):
            r, g, b = pixels[i, j]
            # Simple encryption/decryption using XOR with key
            # The modulo 256 is implicitly handled by the XOR operation on bytes
            # and by the fact that pixel values are 0-255.
            pixels[i, j] = (r ^ key, g ^ key, b ^ key)

    # Construct output filename
    # Get original filename without extension
    original_filename = os.path.splitext(os.path.basename(image_path))[0]
    output_filename = f"{output_prefix}_{original_filename}.png" # Use .png to avoid re-compression artifacts with JPG

    try:
        img.save(output_filename)
        print(f"Image {output_prefix} and saved as {output_filename}")
    except Exception as e:
        print(f"Error saving image: {e}")

def encrypt_image(image_path, key):
    """Encrypts an image."""
    process_image(image_path, key, output_prefix="encrypted")

def decrypt_image(encrypted_path, key):
    """Decrypts an image (uses the same XOR logic as encryption)."""
    process_image(encrypted_path, key, output_prefix="decrypted")


if __name__ == "__main__":
    my_image_path = "1674762922819.PNG.jpg"
    encryption_key = 250

    # 1. Encrypt the image
    print("\n--- Encrypting Image ---")
    encrypt_image(my_image_path, encryption_key)

    # 2. Decrypt the image
    # Note: To decrypt, you must use the EXACT SAME KEY used for encryption,
    # and the input path should be the *encrypted* image's path.
    # The output from the encryption step will be named "encrypted_test_image.png"
    print("\n--- Decrypting Image ---")
    decrypted_image_path = f"encrypted_{os.path.splitext(os.path.basename(my_image_path))[0]}.png"
    decrypt_image(decrypted_image_path, encryption_key)

    print("\n--- Encryption/Decryption Process Complete ---")
    print("Check your directory for 'encrypted_your_image_name.png' and 'decrypted_your_image_name.png'")