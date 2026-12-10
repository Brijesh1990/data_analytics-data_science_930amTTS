# What is PIP in Python?

PIP is the package installer for Python. It is used to install, upgrade, and remove third-party Python packages such as NumPy, Pandas, Flask, Django, and Requests.

PIP downloads packages from the Python Package Index (PyPI), which is the main public repository of Python packages.

PIP is usually installed automatically with modern Python distributions. Check the installed PIP version with:

```powershell
python -m pip --version
```

Using `python -m pip` instead of `pip` ensures that the package is installed for the currently selected Python interpreter.

# Common PIP commands

| Command | Description |
|---|---|
| `python -m pip install package-name` | Install a package |
| `python -m pip install package-name==1.2.3` | Install a specific package version |
| `python -m pip install --upgrade package-name` | Upgrade a package |
| `python -m pip uninstall package-name` | Remove a package |
| `python -m pip list` | Display installed packages |
| `python -m pip show package-name` | Display package information |
| `python -m pip freeze` | List installed packages and versions |
| `python -m pip check` | Check for broken package dependencies |

# Installing a package

```powershell
python -m pip install pandas
```

Install multiple packages in one command:

```powershell
python -m pip install pandas numpy matplotlib
```

After installation, import the package in Python:

```python
import pandas as pd
import numpy as np

print(pd.__version__)
print(np.__version__)
```

# Installing package versions

Install a specific version:

```powershell
python -m pip install requests==2.32.3
```

Install a minimum version:

```powershell
python -m pip install "requests>=2.32"
```

Upgrade PIP itself:

```powershell
python -m pip install --upgrade pip
```

# Using a virtual environment

A virtual environment keeps a project's packages separate from the system-wide Python installation.

```powershell
# Create a virtual environment
python -m venv myenv

# Activate it in Windows PowerShell
myenv\Scripts\Activate.ps1

# Install packages inside the virtual environment
python -m pip install pandas
```

In Windows Command Prompt, activate the environment with:

```bat
myenv\Scripts\activate.bat
```

Deactivate the virtual environment with:

```powershell
deactivate
```

# Requirements file

A `requirements.txt` file lists the packages needed by a Python project.

Example `requirements.txt`:

```text
pandas==2.2.3
numpy==2.1.3
matplotlib==3.9.2
```

Install all packages in the file:

```powershell
python -m pip install -r requirements.txt
```

Create a requirements file from the packages in the current environment:

```powershell
python -m pip freeze > requirements.txt
```