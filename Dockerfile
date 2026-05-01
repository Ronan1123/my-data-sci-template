# Multi-stage build for data science project
FROM python:3.11-slim as base

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace

# Development stage
FROM base as development

COPY pyproject.toml README.md LICENSE ./
COPY src/ src/
COPY tests/ tests/
COPY config/ config/

# Install dependencies with dev tools
RUN pip install -e ".[dev]"

# Expose Jupyter port
EXPOSE 8888

CMD ["jupyter", "notebook", "--ip=0.0.0.0", "--no-browser", "--allow-root"]

# Production stage
FROM base as production

COPY pyproject.toml README.md LICENSE ./
COPY src/ src/
COPY config/ config/

# Install only production dependencies
RUN pip install -e .

CMD ["python"]
