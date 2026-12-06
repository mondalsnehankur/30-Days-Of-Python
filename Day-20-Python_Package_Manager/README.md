# 📘 Day 20 — Python PIP & Package Manager

A complete, runnable project based on **Day 20: Python Package Manager** from
[Asabeneh Yetayeh's 30 Days of Python](https://github.com/Asabeneh/30-Days-Of-Python).

This project covers:

- What PIP is
- Checking the installed PIP version
- Installing, upgrading and uninstalling packages
- Listing installed packages
- Inspecting package information
- `pip freeze` and `requirements.txt`
- Using third-party packages
- Reading data from URLs with `requests`
- Reading JSON APIs
- Creating your own Python package
- Package/module structure and `__init__.py`
- Live API/data analysis exercises
- Offline sample data so the project remains runnable without internet access

> **Modernization note:** The original lesson uses some historical examples
> and URLs that may no longer be maintained. The educational concepts remain
> the same, while this project uses current Python practices and fallback
> datasets where appropriate.

---

## 📁 Project Structure

```text
Day_20_Python_Package_Manager/
│
├── README.md
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
├── run_all.py
├── live_api_exercises.py
│
├── examples/
│   ├── pip_demo.py
│   ├── requests_demo.py
│   └── package_demo.py
│
├── solutions/
│   ├── __init__.py
│   └── day20_solutions.py
│
├── mypackage/
│   ├── __init__.py
│   ├── arithmetic.py
│   └── greet.py
│
└── data/
    ├── README.md
    ├── sample_romeo_and_juliet.txt
    ├── sample_cats.json
    └── sample_countries.json
```

---

# 1. What is PIP?

**PIP** is the standard package installer used with Python installations.

It allows you to install third-party packages from the Python Package Index
(PyPI) and other package sources.

Instead of implementing every utility yourself, you can install reusable
libraries and import them into your programs.

Check PIP:

```bash
python -m pip --version
```

Using `python -m pip` is recommended because it makes it explicit which
Python interpreter is being used.

---

# 2. Installing PIP

Most modern Python installations already include PIP.

Check:

```bash
python -m pip --version
```

If PIP is missing, Python provides:

```bash
python -m ensurepip --upgrade
```

Then verify again:

```bash
python -m pip --version
```

---

# 3. Installing Packages

Install NumPy:

```bash
python -m pip install numpy
```

Install Pandas:

```bash
python -m pip install pandas
```

Install Requests:

```bash
python -m pip install requests
```

For this project, install the dependencies with:

```bash
python -m pip install -r requirements.txt
```

---

# 4. Using NumPy

```python
import numpy as np

values = [1, 2, 3, 4, 5]
array = np.array(values)

print(array)
print(array * 2)
print(array + 2)
```

The purpose here is to demonstrate that a package can be installed with PIP
and then imported into Python.

---

# 5. Using Pandas

```python
import pandas as pd

data = {
    "name": ["Aarav", "Meera", "Kabir"],
    "score": [88, 92, 81]
}

df = pd.DataFrame(data)
print(df)
```

---

# 6. Python Standard Library vs Third-Party Packages

Not every module needs to be installed.

For example, `webbrowser` is part of Python's standard library:

```python
import webbrowser

urls = [
    "https://www.python.org/",
    "https://github.com/"
]

for url in urls:
    webbrowser.open_new_tab(url)
```

This project does **not** automatically open browser tabs. The example is
included for learning purposes.

---

# 7. Uninstalling Packages

```bash
python -m pip uninstall package_name
```

Example:

```bash
python -m pip uninstall numpy
```

PIP asks for confirmation before uninstalling.

---

# 8. Listing Installed Packages

```bash
python -m pip list
```

This displays the packages installed in the current Python environment.

---

# 9. Showing Package Information

```bash
python -m pip show requests
```

For detailed information:

```bash
python -m pip show --verbose requests
```

Typical information includes:

- Package name
- Version
- Summary
- Installation location
- Dependencies
- Metadata

---

# 10. PIP Freeze

`pip freeze` produces package/version pairs suitable for a requirements file.

```bash
python -m pip freeze
```

Save the result:

```bash
python -m pip freeze > requirements-lock.txt
```

A project can then recreate those dependencies with:

```bash
python -m pip install -r requirements-lock.txt
```

### `requirements.txt` vs freeze output

A normal `requirements.txt` often contains the dependencies that the project
actually needs:

```text
requests>=2.31
numpy>=1.26
pandas>=2.0
beautifulsoup4>=4.12
```

A freeze file usually contains every installed package in an environment.

---

# 11. Reading from a URL

Install Requests:

```bash
python -m pip install requests
```

Then:

```python
import requests

url = "https://example.com/"
response = requests.get(url, timeout=15)

print(response.status_code)
print(response.headers)
print(response.text)
```

Always use a timeout for network requests in real applications.

For JSON:

```python
response = requests.get(url, timeout=15)
response.raise_for_status()

data = response.json()
print(data)
```

---

# 12. HTTP Status Codes

Some common HTTP status codes:

| Code | Meaning |
|---:|---|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |

Use:

```python
response.raise_for_status()
```

to raise an exception when an HTTP request fails.

---

# 13. Creating a Python Package

A package is a directory containing Python modules.

This project includes:

```text
mypackage/
├── __init__.py
├── arithmetic.py
└── greet.py
```

### `arithmetic.py`

```python
def add_numbers(*args):
    return sum(args)

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def division(a, b):
    return a / b

def remainder(a, b):
    return a % b

def power(a, b):
    return a ** b
```

### `greet.py`

```python
def greet_person(firstname, lastname):
    return f"{firstname} {lastname}, welcome to the Python package example!"
```

### Importing the package

```python
from mypackage import arithmetic
from mypackage import greet

print(arithmetic.add_numbers(1, 2, 3, 5))
print(arithmetic.subtract(5, 3))
print(arithmetic.multiply(5, 3))
print(arithmetic.division(5, 3))
print(arithmetic.remainder(5, 3))
print(arithmetic.power(5, 3))

print(greet.greet_person("Snehankur", "Mondal"))
```

---

# 14. Why `__init__.py`?

`__init__.py` is commonly used to define package initialization behavior and
to make package structure explicit.

In this project it also exposes selected functions:

```python
from .arithmetic import add_numbers, subtract, multiply, division, remainder, power
from .greet import greet_person
```

This allows:

```python
from mypackage import add_numbers
```

---

# 15. Installing This Project's Dependencies

Create a virtual environment:

### Windows

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install:

```bash
python -m pip install -r requirements.txt
```

---

# 16. Running the Project

Run all demonstrations:

```bash
python run_all.py
```

Run the PIP/package demonstration:

```bash
python examples/pip_demo.py
```

Run the Requests demonstration:

```bash
python examples/requests_demo.py
```

Run the custom package demonstration:

```bash
python examples/package_demo.py
```

Run the Day 20 exercise solutions:

```bash
python solutions/day20_solutions.py
```

Run live API exercises:

```bash
python live_api_exercises.py
```

The live exercise program falls back to local sample data when a network
request cannot be completed.

---

# 💻 Exercises: Day 20

## Exercise 1 — Romeo and Juliet

Read Romeo and Juliet from Project Gutenberg and find the ten most frequent
words.

The solution:

```python
top_words_from_url(url, 10)
```

The implementation downloads the text using Requests and counts words with
`collections.Counter`.

---

## Exercise 2 — Cats API

The original exercise uses The Cat API.

The solution analyses:

### Weight

- Minimum
- Maximum
- Mean
- Median
- Standard deviation

### Lifespan

- Minimum
- Maximum
- Mean
- Median
- Standard deviation

### Frequency table

The program also builds frequency tables for:

- Breed origin/country
- Breed name

Missing numeric values are ignored rather than being treated as zero.

---

## Exercise 3 — Countries API

The solution analyses country data and finds:

### 10 largest countries

Sorted by population.

### 10 most spoken languages

Counts the number of countries in which each language occurs.

### Total number of languages

Counts distinct languages across all countries.

The exercise functions are:

```python
largest_countries(...)
most_spoken_languages(...)
count_total_languages(...)
```

---

## Exercise 4 — UCI Machine Learning Repository

The exercise demonstrates reading a web page using **BeautifulSoup4**.

Install:

```bash
python -m pip install beautifulsoup4
```

Then the program:

1. Requests the UCI dataset page.
2. Checks the HTTP status.
3. Parses HTML.
4. Extracts links.
5. Prints dataset-related links.

Because websites can change their HTML structure, this is intentionally a
general HTML-parsing exercise rather than a hard-coded scraper.

---

# 📊 Offline Demonstration

If you have no internet connection, the project includes:

```text
data/sample_romeo_and_juliet.txt
data/sample_cats.json
data/sample_countries.json
```

The exercise functions can operate on these local datasets.

This makes the project suitable for classroom demonstrations and GitHub
repositories where network access cannot be assumed.

---

# 🧰 Useful PIP Commands

### Install

```bash
python -m pip install package_name
```

### Upgrade

```bash
python -m pip install --upgrade package_name
```

### Uninstall

```bash
python -m pip uninstall package_name
```

### List

```bash
python -m pip list
```

### Show

```bash
python -m pip show package_name
```

### Freeze

```bash
python -m pip freeze
```

### Check for outdated packages

```bash
python -m pip list --outdated
```

### Install from requirements

```bash
python -m pip install -r requirements.txt
```

### Upgrade PIP

```bash
python -m pip install --upgrade pip
```

---

# 📦 Important Packages Discussed

| Area | Package |
|---|---|
| Numerical computing | NumPy |
| Data analysis | Pandas |
| HTTP/API requests | Requests |
| HTML parsing | BeautifulSoup4 |
| Web development | Django, Flask |
| Databases | SQLAlchemy |
| Scientific computing | SciPy |
| Machine learning | Scikit-learn |
| Deep learning | TensorFlow |
| Neural networks | Keras |

These are introduced as examples of the Python ecosystem. They are **not all
installed by this project**.

---

# 🔐 Good Package Management Practices

- Prefer a virtual environment for each project.
- Use `python -m pip` when multiple Python installations exist.
- Keep project dependencies in `requirements.txt`.
- Avoid installing packages globally unless there is a reason.
- Pin exact versions for reproducible deployments when required.
- Review package names before installing them.
- Use timeouts for network requests.
- Do not commit virtual environments such as `.venv/` to Git.

---

# 📚 Learning Outcomes

After completing this project, you should be able to:

- Explain what PIP does.
- Install and uninstall Python packages.
- Inspect installed packages.
- Create and use a requirements file.
- Understand `pip freeze`.
- Import third-party packages.
- Make HTTP GET requests.
- Parse JSON responses.
- Parse basic HTML with BeautifulSoup.
- Create a Python package.
- Organize Python code into modules.
- Use `__init__.py`.
- Analyse data obtained from APIs.

---

## Source

The lesson is based on:

https://github.com/Asabeneh/30-Days-Of-Python

The original Day 20 lesson contains historical package versions and APIs.
This project keeps the original learning objectives while using safer,
current Python conventions and local fallbacks for exercises whose external
services may change.
