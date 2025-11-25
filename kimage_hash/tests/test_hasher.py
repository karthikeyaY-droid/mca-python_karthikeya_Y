import unittest
import os
from PIL import Image
import numpy as np
from kimage_hash.kimage_hash import image_to_sha256 , get_image_info


class TestImageHash(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Create a test image
        cls.test_image = "test_image.png"
        img = Image.new('RGB', (100, 100), color='red')
        img.save(cls.test_image)

    @classmethod
    def tearDownClass(cls):
        # Clean up test image
        if os.path.exists(cls.test_image):
            os.remove(cls.test_image)

    def test_image_to_sha256(self):
        """Test that hash is generated"""
        hash_result = image_to_sha256(self.test_image)
        self.assertIsInstance(hash_result, str)
        self.assertEqual(len(hash_result), 64)  # SHA-256 produces 64 hex characters

    def test_consistent_hash(self):
        """Test that same image produces same hash"""
        hash1 = image_to_sha256(self.test_image)
        hash2 = image_to_sha256(self.test_image)
        self.assertEqual(hash1, hash2)

    def test_get_image_info(self):
        """Test image info extraction"""
        info = get_image_info(self.test_image)
        self.assertIn('dimensions', info)
        self.assertIn('combined_sha256', info)
        self.assertEqual(info['width'], 100)
        self.assertEqual(info['height'], 100)

    def test_file_not_found(self):
        """Test error handling for missing file"""
        with self.assertRaises(FileNotFoundError):
            image_to_sha256("nonexistent.jpg")


if __name__ == '__main__':
    unittest.main()