# Contributing to File Organizer AI

Thank you for your interest in contributing! We welcome bug reports, feature requests, and pull requests.

## Getting Started

1.  **Fork the repository** on GitHub.
2.  **Clone your fork** locally:
    ```bash
    git clone https://github.com/notepad104/file-organizer-ai.git
    cd file-organizer-ai
    ```
3.  **Create a virtual environment**:
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    ```
4.  **Install dependencies** in editable mode:
    ```bash
    pip install -e .
    ```

## Development Workflow

1.  Create a new branch for your feature or fix:
    ```bash
    git checkout -b feature/my-awesome-feature
    ```
2.  Make your changes.
3.  Run the test script to ensure nothing is broken:
    ```bash
    python tst/test_organizer.py
    ```
    *(Note: We are working on migrating to `pytest` for a more robust test suite.)*

## Pull Requests

1.  Push your branch to GitHub:
    ```bash
    git push origin feature/my-awesome-feature
    ```
2.  Open a Pull Request against the `main` branch.
3.  Describe your changes and why they are necessary.

## Code Style

*   Follow PEP 8 guidelines.
*   Keep functions small and focused.
*   Add comments for complex logic.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
