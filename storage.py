import json
from pathlib import Path


DATA_FILE = Path(__file__).parent / "bank_data.json"


def load_accounts():

    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Invalid bank data format.")

        return data

    except json.JSONDecodeError as error:
        raise ValueError(
            "Bank data file contains invalid JSON."
        ) from error


def save_accounts(accounts):

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(accounts, file, indent=4)