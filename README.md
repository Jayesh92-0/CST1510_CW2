<div align="center">

# Python Repo Explorer

**A secure Streamlit web app for exploring, charting, editing and asking an AI about the public GitHub repositories of the Python organisation.**

[![Python](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[Demo Video](https://link-to-video) 

<img src="docs/screenshot-dashboard.png" alt="Dashboard screenshot" width="800">

</div>

---

## About

Python Repo Explorer turns raw GitHub API data into something anyone on a team can browse without writing code. It downloads the public repositories of the [Python organisation on GitHub](https://github.com/python), stores them in a SQLite database, and lets logged-in users search, filter, chart and edit them, or ask an AI assistant questions about the data. After cleaning, the data set has 76 repositories with their language, stars, forks, open issues, size and creation date.

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed, salted passwords; every page except Home is protected
- **SQLite database** – full CRUD (add, edit, delete rows) using parameterised queries, with column names checked against the real table
- **Data page** – search any column, filter by a stars range and sort the table
- **Dashboard page** – headline metrics (row count, average, highest, top language by average) and bar/line charts, with sidebar filters that update everything at once
- **Manage page** – add a new repository, edit one value, or delete a row (with a confirmation tick box)
- **AI chat page** – ask questions about the data using **Google Gemini** (the code also supports Groq and OpenAI by changing one setting); the AI is sent a short summary of the data, not the whole table, and is told not to guess
- **External data** – fetched automatically from the **GitHub REST API** and loaded into SQLite
- **Automated tests** – 11 pytest tests that need no internet and no API key

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.12+ |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |
| AI | Google Gemini API (via the `openai` library's OpenAI-compatible client) |
| Testing | pytest |

## Getting Started

**Prerequisites:** Python 3.12+ and Git.

```bash
git clone https://github.com/your-username/your-repo.git
cd your-repo
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch_data.py               # download the data from the GitHub API into DATA/raw.csv
python load_data.py                # load it into the SQLite database (DATA/app.db)
streamlit run main.py
```

Always run these commands from inside the project folder, otherwise Python cannot find the `app_model` package.

### Configuration

The AI page needs an API key, stored in `.streamlit/secrets.toml`. **Never commit this file** – it is listed in `.gitignore`.

1. Get a free key from [Google AI Studio](https://aistudio.google.com/).
2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.
3. Put your key in it:

```toml
AI_API_KEY = "your-key-here"
```

4. Restart the app.

Without a key, the app still works: the Ask AI page shows these setup steps instead of an error.

To use Groq or OpenAI instead of Gemini, change `AI_PROVIDER` at the top of `app_model/ai.py`.

## Usage

1. **Register** a new account (password of at least 8 characters) and **log in**.
2. Open the **Data** page to search, filter and sort the repositories.
3. Open the **Dashboard** page to see metrics and charts; use the sidebar to choose what to group and measure.
4. Open the **Manage** page to add, edit or delete records (the `row_id` is shown on the Data page).
5. Open the **Ask AI** page to ask questions about the data, for example *"Which language has the most repositories?"*

<img src="docs/screenshot-login.png" alt="Login page" width="400"> <img src="docs/screenshot-chat.png" alt="Ask AI page" width="400">

## Project Structure

```text
CST1510_CW2/
├── main.py                    # Streamlit entry point: Log in / Register
├── pages/
│   ├── 1_Data.py              # Search, filter and sort the data
│   ├── 2_Dashboard.py         # Metrics and charts
│   ├── 3_Manage.py            # Add, edit and delete records
│   └── 4_Ask_AI.py            # AI chat assistant
├── app_model/
│   ├── db.py                  # Database connection
│   ├── schema.py              # Table definitions
│   ├── users.py               # Password hashing, registration and login
│   ├── records.py             # CRUD functions for records
│   ├── session.py             # Login state and the require_login() guard
│   └── ai.py                  # Data summary and AI client
├── tests/
│   └── test_project.py        # Automated tests (pytest)
├── DATA/                      # raw.csv (committed) and app.db (local only)
├── fetch_data.py              # Downloads data from the GitHub API
├── load_data.py               # Loads the data into SQLite
├── .streamlit/
│   ├── secrets.toml.example   # Template for the API key (committed)
│   └── secrets.toml           # Your real API key (not committed)
├── requirements.txt
├── .gitignore
└── README.md
```

The Streamlit pages never contain SQL or password code: they only call functions from `app_model`, so each job lives in one place and can be tested on its own.

## Testing

```bash
python -m pytest
```

The 11 tests cover registration and login, password hashing, CRUD, SQL-injection protection and the AI helper. Each test uses a temporary database, and the AI is replaced by a fake client, so no internet connection or API key is needed.

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection; column names, which cannot be parameters, are checked against the real list of columns.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages call `require_login()`, which checks `st.session_state` and stops the page for logged-out users.

## Deployment (optional)

To deploy on **Streamlit Community Cloud**:

1. Push the repository to GitHub.
2. Create a new app at [share.streamlit.io](https://share.streamlit.io) and select `main.py`.
3. Under *Advanced settings*, choose Python 3.12 or newer and paste the contents of `secrets.toml` under *Secrets*.

The database is not stored on GitHub, so a hosted copy starts with no users.

*If you do not deploy, delete this section and the Live App link above.*

## Author

Jayesh Jaiswal · M01136704 · [GitHub](https://github.com/your-username)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** [GitHub REST API – repositories of the Python organisation](https://api.github.com/orgs/python/repos)
- **Libraries:** [requests](https://docs.python-requests.org/en/latest/index.html), [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/), [openai](https://pypi.org/project/openai/), [pytest](https://docs.pytest.org/)
- **Generative AI:** Not used