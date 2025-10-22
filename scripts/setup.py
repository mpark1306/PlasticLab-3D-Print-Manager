from setuptools import setup, find_packages

setup(
    name="plasticlab",
    version="1.2.0",
    description="3D Print Management Tool - Track your 3D printing projects with dark theme",
    author="Your Name",
    packages=find_packages(),
    install_requires=[
        "PyQt6>=6.6.0",
    ],
    entry_points={
        "console_scripts": [
            "plasticlab=plasticlab.main:main",
        ],
    },
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
)
