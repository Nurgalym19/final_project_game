import json
import os

from settings import RECORD_FILE


def load_records():

    try:

        if not os.path.exists(RECORD_FILE):

            with open(RECORD_FILE, "w") as file:

                json.dump([], file)

        with open(RECORD_FILE, "r") as file:

            return json.load(file)

    except Exception as e:

        print("Load error:", e)

        return []


def save_record(player, seconds):

    try:

        records = load_records()

        records.append({
            "player": player,
            "time": round(seconds, 2)
        })

        with open(RECORD_FILE, "w") as file:

            json.dump(records, file, indent=4)

    except Exception as e:

        print("Save error:", e)


def clear_records():

    try:

        with open(RECORD_FILE, "w") as file:

            json.dump([], file)

    except Exception as e:

        print("Clear error:", e)