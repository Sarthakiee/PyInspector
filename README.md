# 🚀 PyInspector CLI

**PyInspector** is a lightweight Python CLI tool that analyzes your code and reports issues related to style, structure, and potential bugs.

It helps developers write cleaner, more maintainable Python code using static analysis and linting techniques.

---

## 🔍 Features

* ✅ Detects **style violations** using `pycodestyle`
* ⚠️ Identifies **missing docstrings**
* 🔴 Finds **undefined variables**
* 📊 Provides a **code quality score**
* 🛠️ Basic **auto-fix support**
* 💻 Simple and fast **CLI interface**

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/Sarthakiee/PyInspector.git
cd PyInspector
```

### 2. Install dependencies

```bash
pip install pycodestyle
```

---

## ⚙️ Usage

### ▶ Run code analysis

```bash
python reviewer.py your_file.py
```

---

### 🛠 Run with auto-fix (basic)

```bash
python reviewer.py your_file.py --fix
```

---

## 🧪 Example

### Input (`test.py`)

```python
def add(a,b):
    return a+b
```

### Output

```text
Code Review Report
=================

MEDIUM - Line 1: E231 missing whitespace after ','
MEDIUM - Line 2: E225 missing whitespace around operator
```

---

## 🧠 How It Works

PyInspector uses:

* **AST (Abstract Syntax Tree)** for analyzing code structure
* **pycodestyle** for enforcing PEP8 rules
* Custom logic to detect:

  * Undefined variables
  * Missing documentation
  * Code complexity

---

## 📊 Code Quality Score

The tool assigns a score based on issues found:

* 🔴 HIGH → -20 points
* 🟠 MEDIUM → -10 points
* 🟢 LOW → -5 points

---

## 📁 Project Structure

```
PyInspector/
│
├── reviewer.py
├── README.md
├── requirements.txt
```

---

## 🚀 Future Improvements

* 🤖 AI-based code fixing (planned)
* 📊 Detailed reports (JSON output)
* 🌐 Web interface
* ⚡ Performance optimizations

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repo and submit a pull request.

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 👨‍💻 Author

**Sarthak**
GitHub: https://github.com/Sarthakiee

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!
