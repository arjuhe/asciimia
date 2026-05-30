from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="asciimia",
    version="0.1.0",
    description="CLI-based ASCII converter for images and text",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/asciimia",
    project_urls={
        "Bug Tracker": "https://github.com/yourusername/asciimia/issues",
        "Documentation": "https://github.com/yourusername/asciimia#readme",
        "Source Code": "https://github.com/yourusername/asciimia",
    },
    author="A. Hernandez",
    author_email="arjuhe@gmail.com",
    license="MIT",
    packages=find_packages(),
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Multimedia :: Graphics :: Conversion",
        "Topic :: Utilities",
    ],
    keywords="ascii art converter image terminal cli",
    entry_points={
        "console_scripts": [
            "asciimia=asciimia.cli:main",
        ],
    },
    install_requires=[
        "Pillow>=9.0.0",
        "click>=8.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
        ],
    },
    include_package_data=True,
)
