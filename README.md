# Sticky Notes

A Django web app for keeping sticky notes on a board.

## Features

- View all notes on the board, each in its own color
- View a single note on its own page
- Add a note with a title, content and color (yellow, pink, blue or green)
- Edit a note
- Delete a note, with a confirmation page to prevent accidental deletions

## Requirements

- Python 3.12 or newer

## Installation

1. Clone or download this repository, then open a terminal in the folder
   that contains `manage.py`.

2. Create a virtual environment:

   ```
   python -m venv venv
   ```

3. Activate the virtual environment.

   PowerShell:

   ```
   .\venv\Scripts\Activate.ps1
   ```

4. Install the dependencies:

   ```
   pip install -r requirements.txt
   ```

5. Create the database:

   ```
   python manage.py migrate
   ```

6. Start the development server:

   ```
   python manage.py runserver
   ```

7. Open http://127.0.0.1:8000/ in your browser.

## Running the tests

```
python manage.py test notes
```

## Checking code style

The project follows PEP 8. To check it with flake8:

```
flake8
```

## Project structure

```
sticky_notes_project/
├── diagrams/        Use case, sequence and class diagrams
├── notes/           The notes app: model, form, views, URLs,
│                    templates, CSS and tests
├── sticky_notes/    Project settings and main URL configuration
├── manage.py
├── requirements.txt
└── README.md
```