from setuptools import setup, find_packages

setup(
    name="asciimia",
    version="0.1.0",
    description="CLI-based ASCII converter for images and text",
    author="A. Hernandez",
    author_email="arjuhe@gmail",
    packages=find_packages(),
    python_requires=">=3.8",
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
)
