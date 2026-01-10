# 📁 File Organizer CLI

A simple **Python command-line tool** that organizes files in any directory by file type — such as **images, documents, videos, archives, code files, and more**.  
Perfect for cleaning up messy folders like **Downloads** or **Desktop**.

## 🚀 Features

- Organizes files into type-based folders by extension  
- Handles invalid paths and errors safely  
- Optional logging of file operations  
- Lightweight and easy to use  


## 🐍 Virtual Environment Setup (Recommended)

Use a virtual environment to keep dependencies isolated.

### Create the virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

**macOS / Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

> Ensure `python-dotenv` is included in `requirements.txt` so the `.env` file is loaded correctly.

## ▶️ Running the Application
### Option 1: Basic execution

```bash
python main.py
```

### Option 2: Execution with an argument

```bash
python main.py <directory_choice>
```

> 💡 Replace `<directory_choice>` with the directory you want sorting.

