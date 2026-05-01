# Claude Code Guidance for Data Science Projects

## Project Overview
This is a data science project template with best practices for development, testing, and deployment. It includes data processing, feature engineering, model training, and analysis workflows.

## Key Directories
- **src/**: All production source code organized by domain (data, features, models, utils)
- **tests/**: Unit and integration tests using pytest
- **notebooks/**: Jupyter notebooks for exploration and analysis (not part of src/)
- **data/**: Raw and processed data (excluded from version control)
- **models/**: Trained model artifacts (excluded from version control)
- **results/**: Figures, reports, and analysis outputs

## Development Practices

### Code Organization
- Keep source code in `src/` subdirectories
- Use type hints where practical
- Follow PEP 8 style (enforced by Black and Ruff)
- Write docstrings for public functions and classes

### Testing
- Write tests for data processing and model training logic
- Run `make test` before committing
- Aim for reasonable coverage (60%+ for critical paths)
- Use pytest fixtures for reusable test data

### Code Quality
- Format with Black: `make format`
- Lint with Ruff: `make lint`
- Run type checking: `mypy src/`
- All checks run in CI/CD on push

### Configuration
- Use `config.yaml` for environment-specific settings
- Environment variables override config values via `.env`
- Access config via `src.config.Config` class

## Common Commands
```bash
make install      # Install dependencies
make test         # Run tests with coverage
make format       # Format code with Black
make lint         # Lint with Ruff
make clean        # Clean up artifacts
make jupyter      # Start Jupyter notebook server
```

## Working with Claude Code

### Best Practices
1. **Use `/simplify` skill** after making changes to review code quality
2. **Run tests locally** before asking Claude to verify
3. **Follow the structure** - keep src/, tests/, and notebooks separate
4. **Use config system** instead of hardcoding paths or parameters

### When to Create New Modules
Create new modules in `src/` when:
- Adding data processing logic → `src/data/`
- Creating features → `src/features/`
- Building models → `src/models/`
- Generic utilities → `src/utils/`

### Testing Guidance
- Test edge cases (empty data, single samples, extreme values)
- Use fixtures for common test data
- Separate unit tests (fast) from integration tests (slower)

## CI/CD Pipeline
The project includes GitHub Actions that:
- Runs tests on push to any branch
- Tests against Python 3.10, 3.11, 3.12
- Generates coverage reports
- Performs linting checks
- Uploads results to artifacts

## Docker Support
Use Docker for reproducible environments:
```bash
docker-compose up jupyter    # Start Jupyter in Docker
docker build -t my-ds-project .
docker run -it my-ds-project
```

## Git Workflow
- Keep data and models out of version control (see `.gitignore`)
- Commit code, configuration templates, and documentation
- Use meaningful commit messages
- Create branches for new features or experiments

## Dependencies
### Core
- pandas, numpy: data manipulation
- scikit-learn: ML algorithms
- matplotlib, seaborn, plotly: visualization
- jupyter: interactive exploration

### Development
- pytest, pytest-cov: testing
- black: formatting
- ruff: linting
- mypy: type checking

## Quick Start for New Projects
1. Clone this template
2. Update `pyproject.toml` with your project name
3. Create a Python 3.10+ virtual environment
4. Run `make install`
5. Begin adding code to `src/` and tests to `tests/`

## Notes
- Notebooks are for exploration, not production code
- Keep data processing logic in `src/data/` modules
- Use configuration for paths and hyperparameters
- Run tests frequently during development
