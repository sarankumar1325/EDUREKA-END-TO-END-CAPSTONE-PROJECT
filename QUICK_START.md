# 🚀 Quick Setup Guide with UV

## ✅ **Working Setup (Recommended)**

### 1. Install Dependencies
```bash
# Use UV for faster installation
uv pip install -r requirements.txt

# Or use standard pip as fallback
pip install -r requirements.txt
```

### 2. Build Models
```bash
# Make sure MySQL is running, then:
python build_models.py
```

### 3. Run Streamlit App
```bash
# Using UV
uv run streamlit run app.py

# Or standard Python
streamlit run app.py
```

## 🎯 **Windows Quick Start**
```bash
# Just double-click or run:
run_app.bat
```

## 📦 **Package Versions**
- ✅ **Python**: 3.9+ (you have 3.12.1 - perfect!)
- ✅ **NumPy**: 1.26+ (compatible with your Python)
- ✅ **SciPy**: 1.10+ (compatible)
- ✅ **Scikit-learn**: 1.3+ (installed 1.5.2)
- ✅ **Streamlit**: Latest version

## 🛠️ **UV Commands Reference**
```bash
# Package management
uv pip install <package>     # Install package
uv pip list                  # List packages
uv pip install -r requirements.txt  # Install from file

# Running applications  
uv run python script.py     # Run Python script
uv run streamlit run app.py # Run Streamlit app

# Environment management
uv venv                      # Create virtual env
uv cache clean               # Clear cache
```

## 🔧 **Troubleshooting**

### If `uv sync` fails:
- Use `uv pip install -r requirements.txt` instead
- This is because we're not building an installable package

### If packages conflict:
```bash
uv cache clean
uv pip install --force-reinstall -r requirements.txt
```

### If UV not found:
```powershell
# Windows PowerShell
irm https://astral.sh/uv/install.ps1 | iex
```

**Ready to go!** All dependencies are installed and compatible! 🎉
