"""
Setup script for Supplier Sourcing AI
"""
from setuptools import setup, find_packages

setup(
    name="supplier_sourcing_ai",
    version="0.1.0",
    description="Agentic AI platform for automated supplier sourcing",
    author="Your Company",
    packages=find_packages(),
    python_requires=">=3.11",
    install_requires=[
        line.strip()
        for line in open("requirements.txt")
        if line.strip() and not line.startswith("#")
    ],
    entry_points={
        "console_scripts": [
            "supplier-sourcing=main:main",
        ],
    },
)
