from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="image-hash",
    version="0.1.0",
    author="Your Friend's Name",
    author_email="friend@example.com",
    description="Generate unique SHA-256 hashes from image pixel data",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/image-hash",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Multimedia :: Graphics",
    ],
    python_requires=">=3.6",
    install_requires=[
        "Pillow>=8.0.0",
        "numpy>=1.19.0",
    ],
)