from setuptools import setup, find_packages

setup(
    name="dev-synthetix",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "typer[all]",
        "rich",
        "openai",
        "pydantic",
        "pathspec",
        "python-dotenv",
    ],
    entry_points={
        "console_scripts": [
            "synthetix=synthetix.main:app",
        ],
    },
    author="Synthetix AI",
    description="A powerful, autonomous coding agent CLI that runs safely in a local environment.",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/synthetix-ai/dev-synthetix",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.8',
)
