# Quick Start

## 1. Clone the Repository

```bash
git clone <your-repo-url>
cd <project-directory>
```

---

## 2. Start Docker Containers

```bash
docker compose up -d
```

To verify running containers:

```bash
docker ps
```

---

## 3. Setup Python Virtual Environment

### Linux / macOS

```bash
python -m venv py_env
source py_env/bin/activate
```

### Windows

```bash
python -m venv py_env
py_env\Scripts\activate
```

---

## 4. Install Dependencies

```bash
pip install --upgrade pip
pip install duckdb
```

If you are using a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

---

## 5. Run the Application

```bash
python run.py
```

---

# Docker Management Commands

## Stop All Containers

```bash
docker compose down
```

## Restart Containers

```bash
docker compose up -d
```

## Rebuild Containers Without Cache

```bash
docker compose build --no-cache
```

## View Container Logs

```bash
docker compose logs -f
```

---

# Project Structure

```bash
.
├── docker-compose.yml
├── run.py
├── requirements.txt
├── README.md
└── py_env/
```

---

# Notes

* Ensure Docker and Docker Compose are installed before starting.
* Python 3.10+ is recommended.
* Activate the virtual environment before running the project.
