from PIL import Image
import hashlib
import numpy as np


def image_to_sha256(image_path):
    """
    Generate a unique SHA-256 hash from an image combining both RGB and grayscale pixel values.

    Args:
        image_path (str): Path to the image file

    Returns:
        str: SHA-256 hash combining RGB and grayscale pixel data

    Raises:
        FileNotFoundError: If image file doesn't exist
        IOError: If image cannot be opened or processed
    """
    try:
        # Open the image
        img = Image.open(image_path)

        # Get RGB pixel data
        img_rgb = img.convert('RGB')
        rgb_array = np.array(img_rgb)
        rgb_bytes = rgb_array.tobytes()

        # Get grayscale pixel data
        img_gray = img.convert('L')
        gray_array = np.array(img_gray)
        gray_bytes = gray_array.tobytes()

        # Combine both RGB and grayscale data
        combined_bytes = rgb_bytes + gray_bytes

        # Generate SHA-256 hash from combined data
        sha256_hash = hashlib.sha256(combined_bytes).hexdigest()

        return sha256_hash

    except FileNotFoundError:
        raise FileNotFoundError(f"Image file not found: {image_path}")
    except Exception as e:
        raise IOError(f"Error processing image: {str(e)}")


def get_image_info(image_path):
    """
    Get detailed information about the image and its combined hash.

    Args:
        image_path (str): Path to the image file

    Returns:
        dict: Image information including dimensions, mode, and combined hash
    """
    img = Image.open(image_path)

    # Get combined hash
    combined_hash = image_to_sha256(image_path)

    # Get pixel data for display
    pixel_array = np.array(img)

    info = {
        'dimensions': img.size,
        'width': img.size[0],
        'height': img.size[1],
        'mode': img.mode,
        'total_pixels': img.size[0] * img.size[1],
        'combined_sha256': combined_hash,
        'sample_pixels': pixel_array[:3, :3].tolist() if pixel_array.size > 0 else []
    }

    return info