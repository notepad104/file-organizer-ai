# File Organizer AI

An intelligent CLI tool that organizes your files into logical folders using AWS Bedrock (Claude 3 Haiku). It uses a two-step process:
1.  **Global Planning**: Analyzes all filenames to create a cohesive folder structure.
2.  **Content Verification**: Checks file content to refine categorization.

## Features

*   **AI-Powered**: Uses LLMs to understand context and categorize files intelligently.
*   **Content Aware**: Reads PDFs, DOCX, and text files to ensure accurate sorting.
*   **Safe**: Previews changes before moving files. Handles duplicate filenames by timestamping.
*   **Extensible**: Easy to add support for more file types.

## Prerequisites

*   Python 3.9+
*   AWS Credentials with access to Bedrock (Claude 3 Haiku)

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/yourusername/file-organizer-ai.git
    cd file-organizer-ai
    ```

2.  Install the package:
    ```bash
    pip install -e .
    ```

3.  Set up environment variables:
    Create a `.env` file in your project root (or export them in your shell):
    ```bash
    cp .env.example .env
    ```
    
    Edit `.env` if you want to change the model or region:
    ```dotenv
    BEDROCK_MODEL_ID=anthropic.claude-3-haiku-20240307-v1:0
    AWS_DEFAULT_REGION=us-east-1
    ```

## Usage

Run the organizer on a directory:

```bash
file-organizer ~/Downloads
```

### Options

*   `--dry-run`: Show what would happen without moving files.
    ```bash
    file-organizer ~/Downloads --dry-run
    ```
*   `--yes` / `-y`: Skip confirmation prompt.
    ```bash
    file-organizer ~/Downloads -y
    ```

## Development

To run tests:
```bash
python test_organizer.py
```

## License

MIT