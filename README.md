# Data Science Project Template

A production-ready template for data science projects with professional tooling, testing, CI/CD, and containerization support.

## Features

✨ **Modern Python Setup**
- Organized project structure with clear separation of concerns
- Type hints and modern Python 3.10+ practices
- Professional dependency management with `pyproject.toml`

🧪 **Testing & Quality**
- pytest for comprehensive unit and integration testing
- Automatic code formatting with Black
- Linting with Ruff for code quality
- Type checking with mypy
- Coverage reporting

📦 **VS Code Integration**
- Workspace settings optimized for Python development
- Recommended extensions for productive workflows
- Debug configurations included

🚀 **CI/CD Ready**
- GitHub Actions workflows for automated testing
- Tests run on multiple Python versions (3.10, 3.11, 3.12)
- Coverage reports and artifact uploads
- Code quality checks on every push

🐳 **Docker Support**
- Dockerfile for containerized environments
- docker-compose.yml with Jupyter service
- Reproducible development and deployment

⚙️ **Configuration System**
- YAML-based configuration with environment variable overrides
- Type-safe config loader
- Support for development/production environments

## Project Structure

```
my-data-sci-template/
├── src/                    # Source code (modules)
│   ├── data/              # Data loading and processing
│   ├── features/          # Feature engineering
│   ├── models/            # Model training and evaluation
│   └── utils/             # Utility functions
├── tests/                 # Unit and integration tests
├── notebooks/             # Jupyter notebooks for exploration
├── data/                  # Data directory (local, not versioned)
│   ├── raw/              # Original immutable data
│   └── processed/        # Cleaned and transformed data
├── models/                # Trained model artifacts (local)
├── results/               # Analysis outputs and figures
├── config/                # Configuration files
├── .vscode/               # VS Code workspace settings
├── .github/workflows/     # CI/CD pipelines
├── pyproject.toml        # Project configuration and dependencies
└── Makefile              # Common development commands
```

## Quick Start

### Prerequisites
- Python 3.10 or higher
- pip or conda package manager

### Installation

1. **Clone the template**
   ```bash
   git clone <this-repository>
   cd my-data-sci-template
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   make install
   # Or: pip install -e ".[dev]"
   ```

4. **Start development**
   ```bash
   # Run tests
   make test
   
   # Start Jupyter
   make jupyter
   
   # Format code
   make format
   ```

## Development Workflow

### Common Commands

```bash
make install      # Install project and dependencies
make test         # Run tests with coverage report
make format       # Format code with Black
make lint         # Lint with Ruff
make type-check   # Run type checking
make clean        # Remove build artifacts and cache
make jupyter      # Start Jupyter notebook server
make all-checks   # Run format, lint, type-check, and test
```

### Code Organization

**Adding source code:**
- Data processing → `src/data/loaders.py`
- Feature engineering → `src/features/engineering.py`
- Model training → `src/models/training.py`
- Utilities → `src/utils/helpers.py`

**Writing tests:**
```bash
# Create test file: tests/test_data.py
# Run: pytest tests/test_data.py
# Generate coverage: pytest --cov=src
```

### Configuration

Edit `config/config.yaml` for environment-specific settings:
```yaml
data:
  raw_path: data/raw
  processed_path: data/processed
  
model:
  test_size: 0.2
  random_state: 42
```

Override with environment variables:
```bash
export CONFIG_DATA_RAW_PATH=/custom/path
```

Load configuration in code:
```python
from src.config import Config

config = Config()
print(config.data.raw_path)
```

## Docker

### Build and Run

```bash
# Build image
docker build -t my-ds-project .

# Run with mounted volumes
docker run -it -v $(pwd):/workspace my-ds-project

# Using docker-compose
docker-compose up jupyter
```

Access Jupyter at `http://localhost:8888`

## CI/CD Pipeline

GitHub Actions automatically:
- ✅ Runs tests on every push
- ✅ Tests across Python 3.10, 3.11, 3.12
- ✅ Generates coverage reports
- ✅ Runs code quality checks
- ✅ Uploads artifacts for review

View results in the Actions tab of your GitHub repository.

## VS Code Setup

1. **Open the project in VS Code**
   ```bash
   code .
   ```

2. **Install recommended extensions**
   - You'll see a notification suggesting extensions
   - Click "Install All" or install manually from `.vscode/extensions.json`

3. **Select Python interpreter**
   - Command Palette → Python: Select Interpreter
   - Choose the `.venv` environment

4. **Verify setup**
   - Code formatting should trigger on save
   - Linting warnings should appear inline
   - Tests should be discoverable

## Testing

Write tests in the `tests/` directory following pytest conventions:

```python
# tests/test_example.py
import pytest
from src.data.loaders import load_data

def test_load_data_returns_dataframe():
    df = load_data("path/to/data.csv")
    assert df is not None
    assert len(df) > 0
```

Run tests:
```bash
pytest                           # Run all tests
pytest tests/test_data.py       # Run specific test file
pytest -k test_load             # Run tests matching pattern
pytest --cov=src                # Generate coverage report
```

## Dependencies

### Core
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing
- **scikit-learn** - Machine learning algorithms
- **matplotlib, seaborn, plotly** - Visualization
- **jupyter** - Interactive notebooks

### Development
- **pytest** - Testing framework
- **black** - Code formatter
- **ruff** - Fast Python linter
- **mypy** - Static type checker

See `pyproject.toml` for version specifications.

## Tips & Best Practices

1. **Organize data processing** - Keep complex logic in `src/data/`
2. **Write tests early** - Test data loaders and feature transformations
3. **Use configuration** - Don't hardcode paths or parameters
4. **Keep notebooks exploratory** - Production code belongs in `src/`
5. **Document assumptions** - Comments for non-obvious logic
6. **Run tests locally** - Before pushing to GitHub

## Next Steps

1. Update project name in `pyproject.toml`
2. Update author information
3. Start adding code to `src/`
4. Write tests in `tests/`
5. Push to GitHub and monitor CI/CD results
6. Customize Docker image if needed

## License

MIT License - see LICENSE file for details

## Questions or Issues?

- See [CLAUDE.md](CLAUDE.md) for Claude Code integration guidance
- See [SETUP.md](docs/SETUP.md) for detailed setup instructions
- Check GitHub Issues for troubleshooting
