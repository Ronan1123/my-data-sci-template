# Detailed Setup Instructions

## System Requirements

- Python 3.10 or higher
- pip or conda package manager
- Git (for version control)
- Docker (optional, for containerization)

## Step-by-Step Setup

### 1. Clone or Create Project

```bash
# If cloning from GitHub
git clone <repository-url>
cd my-data-sci-template

# Or copy the template
cp -r path/to/template my-data-sci-template
cd my-data-sci-template
```

### 2. Create Virtual Environment

**Using venv (recommended):**
```bash
python -m venv .venv

# Activate on Linux/Mac
source .venv/bin/activate

# Activate on Windows
.venv\Scripts\activate
```

**Using conda:**
```bash
conda create -n my-data-sci python=3.11
conda activate my-data-sci
```

### 3. Install Dependencies

**Development setup (includes testing and linting tools):**
```bash
make dev-install
# Or: pip install -e ".[dev]"
```

**Production setup (core dependencies only):**
```bash
make install
# Or: pip install -e .
```

### 4. Verify Installation

```bash
# Check Python version
python --version

# List installed packages
pip list

# Run a simple test
pytest tests/ -v

# Check code formatting
black --check src/

# Run linting
ruff check src/
```

## VS Code Setup

### 1. Open Project in VS Code

```bash
code .
```

### 2. Install Recommended Extensions

You'll see a notification suggesting extensions. Either:
- Click "Install All" to install all recommendations
- Or install manually:
  - Python (ms-python.python)
  - Pylance (ms-python.vscode-pylance)
  - Black Formatter (ms-python.black-formatter)
  - Ruff (charliermarsh.ruff)
  - Jupyter (ms-toolsai.jupyter)

### 3. Select Python Interpreter

1. Open Command Palette (Ctrl+Shift+P / Cmd+Shift+P)
2. Search for "Python: Select Interpreter"
3. Choose the `.venv` environment created above

### 4. Verify VS Code Setup

- Create a test file `test.py`:
```python
import pandas as pd

df = pd.DataFrame({"a": [1, 2, 3]})
print(df)
```

- Save the file (Ctrl+S / Cmd+S)
- Code should auto-format with Black
- You should see linting warnings if the code doesn't follow standards

## Docker Setup

### Build Docker Image

```bash
# Build for development (with all tools)
docker build -t my-data-sci:dev --target development .

# Build for production (core dependencies only)
docker build -t my-data-sci:prod --target production .
```

### Run with Docker Compose

```bash
# Start Jupyter service
docker-compose up jupyter

# Access at http://localhost:8888

# Start interactive workspace
docker-compose run workspace

# View all services
docker-compose ps
```

### Run Standalone Container

```bash
# Interactive development
docker run -it -v $(pwd):/workspace my-data-sci:dev /bin/bash

# Run Jupyter
docker run -it -p 8888:8888 -v $(pwd):/workspace my-data-sci:dev \
  jupyter notebook --ip=0.0.0.0 --allow-root
```

## Configuration Setup

### 1. Create .env File

```bash
# Copy template
cp .env.example .env

# Edit .env with your settings
nano .env
```

### 2. Set Environment Variables (Optional)

Override config values via environment variables:
```bash
export CONFIG_DATA_RAW_PATH=/custom/data/path
export CONFIG_MODEL_RANDOM_STATE=123
```

### 3. Access Configuration in Code

```python
from src.config import get_config

config = get_config()
print(config.data.raw_path)
print(config.model.random_state)
```

## Common Tasks

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_data.py

# Run tests matching pattern
pytest -k test_load

# Generate coverage report
pytest --cov=src --cov-report=html

# View HTML coverage report
open htmlcov/index.html
```

### Code Quality

```bash
# Format all code
make format

# Check formatting without changing
black --check src/ tests/

# Lint code
make lint

# Type checking
make type-check

# Run all checks
make all-checks
```

### Jupyter Notebooks

```bash
# Start Jupyter server
make jupyter

# Or start Jupyter Lab
make jupyter-lab

# Access at http://localhost:8888
```

### Data Processing

Place raw data in `data/raw/`:
```python
from src.config import get_config
from src.data.loaders import load_csv

config = get_config()
df = load_csv(f"{config.data.raw_path}/mydata.csv")
```

Process and save to `data/processed/`:
```python
from src.data.loaders import save_csv

save_csv(df, f"{config.data.processed_path}/processed_data.csv")
```

## Troubleshooting

### ImportError: No module named 'src'

**Solution:**
```bash
# Make sure you're in the project root directory
cd my-data-sci-template

# Reinstall in development mode
pip install -e .
```

### Python version mismatch

Check your Python version:
```bash
python --version
```

If Python 3.9 or lower, install Python 3.10+:
- Download from python.org
- Or use your system package manager: `brew install python@3.11`

### Module not found in VS Code

1. Verify Python interpreter is selected (bottom-left in VS Code)
2. Restart VS Code
3. Run `pip install -e ".[dev]"` again

### Docker build fails

```bash
# Clean previous builds
docker system prune

# Build again with no cache
docker build --no-cache -t my-data-sci:dev .
```

### Jupyter kernel issues

```bash
# Install ipykernel
pip install ipykernel

# Register kernel
python -m ipykernel install --user --name my-data-sci --display-name "My Data Sci"
```

## Next Steps After Setup

1. **Explore Example Data**: Place sample data in `data/raw/`
2. **Create Notebooks**: Start with `notebooks/01_exploration.ipynb`
3. **Develop Features**: Add feature engineering in `src/features/`
4. **Build Models**: Implement models in `src/models/`
5. **Write Tests**: Add tests in `tests/` directory
6. **Push to GitHub**: Initialize git and push your work

## Resources

- [Python Documentation](https://docs.python.org/3/)
- [Pandas Documentation](https://pandas.pydata.org/)
- [Scikit-learn Documentation](https://scikit-learn.org/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Black Code Formatter](https://black.readthedocs.io/)
- [Ruff Linter](https://github.com/astral-sh/ruff)
