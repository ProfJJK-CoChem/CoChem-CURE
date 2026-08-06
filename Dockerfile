# Copyright 2026 CoChem Project Family. All rights reserved.
# Apache License 2.0
# CoChem-CURE Base Image

FROM ubuntu:22.04

# Prevent interactive prompts during apt installations
ENV DEBIAN_FRONTEND=noninteractive

# Update and install critical system dependencies, OpenMPI, and Git
RUN apt-get update && apt-get install -y \
    python3.11 \
    python3.11-venv \
    python3-pip \
    git \
    openmpi-bin \
    libopenmpi-dev \
    wget \
    build-essential \
    texlive-full \
    && rm -rf /var/lib/apt/lists/*

# Alias python3 to python3.11
RUN ln -sf /usr/bin/python3.11 /usr/bin/python3

# Install core CoChem-CURE computational and telemetry dependencies
# Note: PySCF is installed here for local fast-pass quantum calculations and PES generation.
RUN pip3 install --no-cache-dir \
    jupyterlab \
    ipywidgets \
    pyscf \
    ase \
    networkx \
    numpy \
    scipy \
    pydantic \
    gitpython \
    requests \
    jinja2

# Set the working directory for student ingestion
WORKDIR /workspace

# Expose the JupyterLab port
EXPOSE 8888

# Launch JupyterLab locked to the workspace directory.
# A default token 'cochem-cure' is set for easy TA dashboard access.
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root", "--NotebookApp.token='cochem-cure'"]