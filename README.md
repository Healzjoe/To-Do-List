# To-Do List (Flask)

A simple to-do app built with Flask. No sign-up needed: each browser gets its own private task list, stored by a signed cookie.

<img width="811" height="669" alt="image" src="https://github.com/user-attachments/assets/2ede1421-d54b-42c0-9425-7c770c47db13" />


## Features

- Add, edit, and delete tasks
- Mark tasks as done or pending
- Filter by All, Pending, or Completed
- Search tasks
- Live counts for total, completed, and pending tasks
- Light and dark mode (remembered in the browser)
- Responsive layout for phones and desktops
- Success and error messages that fade after 5 seconds

## Built With

- Python and Flask
- Flask-SQLAlchemy (SQLite database)
- Flask-WTF (forms and CSRF protection)
- HTML, CSS, and a little JavaScript

## Run It Locally

1. **Clone the project and open the folder**

   ```bash
   git clone https://github.com/your-username/your-repo.git
   cd your-repo
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # Mac / Linux
   ```

3. **Install the requirements**

   ```bash
   pip install -r requirements.txt
   ```

4. **Create a `.env` file** in the project folder with a secret key:

   ```
   SECRET_KEY=paste-a-long-random-string-here
   ```

   You can generate one with:

   ```bash
   python -c "import secrets; print(secrets.token_hex(32))"
   ```

5. **Start the app**

   ```bash
   python main.py
   ```

   Then open http://127.0.0.1:5000 in your browser.

## Project Structure
├── main.py              # Routes and app setup
├── models.py            # Database model (Task)
├── form.py              # Task form and validation
├── requirements.txt
├── static/
│   ├── css/styles.css   # Styling and dark mode colors
│   └── js/app.js        # Theme toggle and message fade
├── templates/
│   ├── index.html       # Home page
│   └── edit.html        # Edit page
└── instance/            # SQLite database (created automatically)

## How It Works

- Each visitor gets a random ID saved in a signed session cookie.
- Every task is saved with that ID, and every query filters by it, so people only see their own tasks.
- All changes (add, edit, toggle, delete) use POST requests with CSRF protection.

## Notes

- Tasks live in the browser's cookie link. Clearing cookies or switching browsers starts a new list.
- Each browser is limited to 200 tasks.
- Before deploying publicly, set `SECRET_KEY` on the host, serve over HTTPS, and enable `SESSION_COOKIE_SECURE = True` in `main.py`.
