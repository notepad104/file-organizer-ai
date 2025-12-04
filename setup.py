from setuptools import setup, find_packages

setup(
    name="file-organizer-ai",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "typer",
        "rich",
        "boto3",
        "python-dotenv",
        "pypdf",
        "python-docx",
        "langchain-aws",
        "langchain-core",
    ],
    entry_points={
        "console_scripts": [
            "file-organizer=file_organizer_ai.cli:main",
        ],
    },
    author="Shubham Aggarwal",
    description="AI-powered file organizer using AWS Bedrock",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/notepad104/file-organizer-ai",
    python_requires=">=3.9",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
        "Topic :: Utilities",
    ],
)
