# Image Hash

Generate unique SHA-256 hashes from image pixel data combining both RGB and grayscale values.

## Installation
```bash
pip install image-hash
```

Or install from source:
```bash
git clone https://github.com/yourusername/image-hash.git
cd image-hash
pip install -e .
```

## Usage
```python
from image_hash import image_to_sha256, get_image_info

# Generate a unique hash from an image
hash_code = image_to_sha256("photo.jpg")
print(f"Image Hash: {hash_code}")

# Get detailed image information
info = get_image_info("photo.jpg")
print(f"Dimensions: {info['dimensions']}")
print(f"Hash: {info['combined_sha256']}")
```

## Features

- 🎨 Combines RGB and grayscale pixel data for robust fingerprinting
- 🔒 SHA-256 cryptographic hashing
- 📊 Extract detailed image information
- 🚀 Simple and intuitive API

## Use Cases

- **Image fingerprinting** - Create unique identifiers for images
- **Duplicate detection** - Find identical images in large collections
- **Integrity verification** - Verify images haven't been modified
- **Content addressing** - Use hash as a unique reference

## Requirements

- Python 3.6+
- Pillow
- NumPy

## License

MIT License