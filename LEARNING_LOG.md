# Learning Log: Azure Superstore Analysis

A running record of what I built, what broke, how I fixed it, and what I learned.
Update this after every session.

## Progress

**Overall:** `█████░░░░░░░░░░░░░░░░` 5 / 21 tasks (24%)

| Stage | Progress | Status |
| --- | --- | --- |
| Day 1: Setup, storage and SQL | `█████░` 5 / 6 | In progress |
| Day 2: Exploration in Python | `░░░░░` 0 / 5 | Not started |
| Day 3: A simple model | `░░░` 0 / 3 | Not started |
| Day 4: Power BI dashboard | `░░░░` 0 / 4 | Not started |
| Day 5: Wrap up | `░░░` 0 / 3 | Not started |

### Day 1 checklist
- [x] Activate Azure for Students and create a resource group
- [x] Download the Superstore dataset and create the GitHub repo
- [x] Create a Storage Account and upload the CSV to Blob Storage
- [x] Create an Azure SQL Database (free offer)
- [x] Load the CSV into a `sales` table
- [ ] Write 5 business queries

---

## Session 1: Azure setup, storage and GitHub

### What I did
1. Activated **Azure for Students** through my GitHub Student Pack.
2. Created a **resource group**: a folder in Azure that holds related resources.
3. Created a **storage account** (`kylesuperstore01`):
   - Primary service: Azure Blob Storage / Data Lake Gen2
   - Performance: Standard, Redundancy: LRS (the cheapest options)
4. Created a **container** called `raw-data` and uploaded the Superstore CSV.
5. Downloaded the **Superstore Sales** dataset (Vivek Chowdhury) from Kaggle.
6. Created a public GitHub repo, `azure-superstore-analysis`, with a README, a Python `.gitignore` and an MIT license.
7. Set up my local folders: `Development/Data Science/Azure/azure-superstore-analysis`

### Problems and fixes
| Problem | Cause | Fix |
| --- | --- | --- |
| No "Budgets" option in Cost Management | Student subscriptions don't always support budgets | Skipped it. Azure for Students has a built-in spending limit, so I can't be charged. |
| The new resource group didn't show up when creating the storage account | The portal list didn't refresh | Created a new resource group from the storage account form instead |
| Two "Storage accounts" options | One is the old "classic" version | Used the regular one (green icon), not classic |
| Two "Southeast Asia" regions | Different region versions | Picked plain "Southeast Asia" (Singapore) |

### Concepts learned
- **Resource group**: a container that groups related Azure resources so you can manage or delete them together.
- **Blob Storage**: cloud file storage, like Google Drive for data files. You can't run SQL on it directly.
- **Container**: a folder inside a storage account.
- **LRS**: Locally Redundant Storage. Data is copied within one data centre, which makes it the cheapest option.

---

## Session 2A: Azure SQL Database and loading the data

### What I did
1. Created an **Azure SQL Database** using the **free offer**:
   - Server: `superstore-sql-server.database.windows.net`
   - Authentication: SQL authentication (username and password)
   - Networking: allowed Azure services to access the server
2. Added my Mac's IP to the **server firewall** (Set server firewall, then Add your client IPv4 address).
3. Installed the **SQL Server (mssql)** extension in VS Code and connected to the database.
4. Installed **Python 3.12** with Homebrew and created a virtual environment.
5. Installed `pandas`, `sqlalchemy` and `pymssql`.
6. Wrote `load_data.py`, which reads the CSV, cleans the column names and uploads it as a `sales` table.
7. Loaded **9,994 rows and 21 columns** into Azure SQL.

### Problems and fixes
| Problem | Cause | Fix |
| --- | --- | --- |
| `pymssql` failed to install | Python 3.14 is too new and pymssql has no build for it yet | Installed Python 3.12 with Homebrew and rebuilt `.venv` with it |
| `Import "sqlalchemy" could not be resolved` (Pylance) | VS Code was using the wrong Python interpreter | Command+Shift+P, "Python: Select Interpreter", then picked `.venv/bin/python` |
| `FileNotFoundError: data/superstore.csv` | The CSV was in the main folder and had a different name | Made a `data/` folder, moved the CSV into it and fixed the path |
| CSV kept showing up in Git changes | `data/*.csv` only ignores CSVs inside `data/` | Moving the CSV into `data/` fixed it |
| `No module named 'pyodbc'` | The script used `mssql+pyodbc`, but I'd installed `pymssql` | Switched the connection to `mssql+pymssql` |
| `Login timeout expired` | The free database pauses when idle and takes time to wake up | Ran the script again once the database was awake (now has a 60-second timeout) |
| Stuck at a `dquote>` prompt in the terminal | An unclosed `"` in the commit message | Pressed Ctrl+C, then retyped with one pair of quotes |
| Couldn't rename the database | Azure doesn't allow renaming in the portal | Kept the name. It's possible later with `ALTER DATABASE ... MODIFY NAME` |

### Concepts learned
- **Blob vs SQL**: Blob stores files; SQL stores tables you can query. Power BI and SQL queries need the table.
- **Firewall rule**: Azure SQL blocks every connection by default. Your IP must be allowed, and it can change.
- **Virtual environment (`.venv`)**: an isolated Python setup per project, so packages don't clash.
- **SQL authentication vs Entra ID**: a username and password vs signing in with a Microsoft account (common at companies).
- **Serverless / auto-pause**: the free database sleeps when unused, so the first connection is slow.
- **`getpass`**: lets you type a password without showing it or storing it in code.

### Session 2B wrap-up: Git housekeeping

#### What I did
1. (the learning log)
2. (the queries folder)
3. (ignoring .DS_Store)

#### Problems and fixes
| Problem | Cause | Fix |
| --- | --- | --- |
| (.DS_Store keeps showing up) | macOS creates it in folders to save Finder settings | Added .DS_Store to .gitignore and ran git rm --cached .DS_Store |
| (empty folder not in Git) | Git only tracks files, not empty folders | It will show up once there's a file inside, like business_queries.sql |

#### Concepts learned
- **Markdown is static**: ...
- **`&&`**: ...
- **`git rm --cached`**: ...
- **`chore:`**: ...

---

## Git cheat sheet (commands I used)

| Command | What it does |
| --- | --- |
| `git clone <url>` | Downloads a repo from GitHub to my computer |
| `cd <folder>` | Moves the terminal into a folder (Git commands only work inside the repo) |
| `git status` | Shows changed, staged and untracked files |
| `git add <file>` | Stages a file for the next commit |
| `git commit -m "message"` | Saves a snapshot **locally** with a message |
| `git push` | Sends local commits to GitHub |
| `git log` | Shows the commit history |
| Ctrl+C | Cancels a stuck command (like a `dquote>` prompt) |

### Commit message style (Conventional Commits)
- `feat:` new work. Example: `feat: load Superstore CSV into Azure SQL`
- `fix:` a correction
- `docs:` documentation. Example: `docs: add README and ignore raw data`

### Other terminal commands
| Command | What it does |
| --- | --- |
| `ls` | Lists files in the current folder |
| `mkdir data` | Creates a folder |
| `mv file data/` | Moves a file into a folder |
| `python3.12 -m venv .venv` | Creates a virtual environment |
| `source .venv/bin/activate` | Turns the environment on |
| `deactivate` | Turns it off |
| `pip install <package>` | Installs a Python package |

---

## Next up
- [ ] Write 5 business queries: monthly sales, top products, profit by region, sales by segment and one window function
- [ ] Save them in `sql/business_queries.sql` and commit