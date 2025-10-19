# test_env.py
from dotenv import load_dotenv
import os
from pathlib import Path

cwd = Path.cwd()
env_path = cwd / ".env"

print("Current working dir:", cwd)
print(".env path:", env_path)
print(".env exists?:", env_path.exists())

if env_path.exists():
    ok = load_dotenv(dotenv_path=env_path)
    print("load_dotenv returned:", ok)
else:
    print("Skipping load_dotenv because .env not found at the project root.")

print("USER_EMAIL:", os.getenv("USER_EMAIL"))
print("USER_NAME :", os.getenv("USER_NAME"))
print("USER_STACK:", os.getenv("USER_STACK"))
