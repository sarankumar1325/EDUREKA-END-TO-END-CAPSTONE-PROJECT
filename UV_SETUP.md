# AdventureWorks ML Platform - UV Setup Guide

## Quick Start with UV

### Option 1: Automatic Setup (Recommended)

**Windows:**
```bash
# Double-click or run:
run_app.bat
```

**Linux/Mac:**
```bash
chmod +x setup_uv.sh
./setup_uv.sh
```

### Option 2: Manual UV Setup

#### 1. Install UV (if not already installed)

**Windows (PowerShell):**
```powershell
irm https://astral.sh/uv/install.ps1 | iex
```

**Linux/Mac:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

#### 2. Create Virtual Environment
```bash
uv venv
```

#### 3. Install Dependencies
```bash
# Using requirements.txt
uv pip install -r requirements.txt

# OR using pyproject.toml
uv pip install -e .

# With optional ML extras
uv pip install -e .[ml-extra]
```

#### 4. Train Models
```bash
uv run python build_models.py
```

#### 5. Run Streamlit App
```bash
uv run streamlit run app.py
```

## UV Benefits

- ✅ **10-100x faster** than pip
- ✅ **Better dependency resolution**
- ✅ **Automatic virtual environment management**
- ✅ **Cross-platform compatibility**
- ✅ **Built-in project management**

## UV Commands Reference

```bash
# Project setup
uv init                    # Initialize new project
uv venv                    # Create virtual environment
uv pip install <package>   # Install packages
uv run <command>           # Run commands in venv
uv sync                    # Sync dependencies

# Dependency management
uv add <package>           # Add dependency to pyproject.toml
uv remove <package>        # Remove dependency
uv lock                    # Generate lock file
uv pip list               # List installed packages

# Environment management
uv python install 3.11    # Install Python version
uv python list            # List available Python versions
```

## Troubleshooting

### UV Not Found
If UV command is not recognized, restart your terminal or add UV to PATH:

**Windows:**
```powershell
$env:PATH = "$env:USERPROFILE\.cargo\bin;$env:PATH"
```

**Linux/Mac:**
```bash
export PATH="$HOME/.cargo/bin:$PATH"
```

### Package Installation Issues
```bash
# Clear UV cache
uv cache clean

# Force reinstall
uv pip install --force-reinstall -r requirements.txt

# Use verbose output
uv pip install -v <package>
```

### Virtual Environment Issues
```bash
# Remove and recreate venv
rm -rf .venv
uv venv
uv pip install -r requirements.txt
```

## Project Structure with UV

```
├── pyproject.toml          # UV project configuration
├── requirements.txt        # Fallback for pip compatibility
├── build_models.py         # ML training script (UV-aware)
├── app.py                 # Streamlit application
├── run_app.bat            # Windows UV setup script
├── setup_uv.sh            # Linux/Mac UV setup script
└── .venv/                 # UV virtual environment (auto-created)
```

Ready to get started? Run the setup script for your platform! 🚀
