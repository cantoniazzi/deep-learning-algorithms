# Reproducible environment for running the notebooks, tests and linters.
# Usage: see the "Running with Docker" section of README.md.
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    VENV=/opt/venv \
    PATH=/opt/venv/bin:$PATH

RUN apt-get update \
    && apt-get install -y --no-install-recommends make git \
    && rm -rf /var/lib/apt/lists/*

# Non-root user whose UID matches the host user, so files written to the
# bind-mounted workspace (executed notebooks, caches) keep the right owner.
ARG LOCAL_UID=1000
RUN useradd --create-home --uid "${LOCAL_UID}" dev \
    && python -m venv "${VENV}" \
    && chown -R dev "${VENV}"

WORKDIR /workspace
USER dev

# Install dependencies first (cached layer), then the package in editable mode.
# At runtime the repository is bind-mounted over /workspace, so edits to src/
# are picked up without rebuilding the image.
COPY --chown=dev pyproject.toml README.md ./
COPY --chown=dev src/ src/
RUN pip install --upgrade pip && pip install -e ".[dev]"

EXPOSE 8888
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser"]
