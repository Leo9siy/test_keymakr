import asyncio
import csv

import httpx

from src.celery_.main import app


FETCH_URL = "https://jsonplaceholder.typicode.com/users"
CSV_FILENAME = "src/scripts/scratch/tasks.csv"


async def fetch():
    async with httpx.AsyncClient() as client:
        response = await client.get(url=FETCH_URL)
        response.raise_for_status()

        json_data = response.json()

        with open(CSV_FILENAME, mode="w", newline="") as csv_file:
            fieldnames = ["id", "username", "email"]

            writer = csv.DictWriter(csv_file, fieldnames=fieldnames, extrasaction="ignore")

            writer.writeheader()
            writer.writerows(json_data)

@app.task
def scratch_task():
    result = asyncio.run(fetch())
    return result