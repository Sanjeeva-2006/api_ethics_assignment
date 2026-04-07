import requests
import time

# --- API Configuration ---
API_URL = "https://healthstats-api.example.com/records"
API_KEY = "dummy_key"  # using dummy key for assignment

records = []

for page in range(1, 101):
    try:
        response = requests.get(API_URL, params={"page": page, "key": API_KEY}, timeout=5)

        # If API fails, stop safely
        if response.status_code != 200:
            print(f"Stopping: API returned status {response.status_code}")
            break

        data = response.json()

        # Stop if no more data
        if not data.get("results"):
            print("No more data available.")
            break

        # Process only required fields (no raw PII)
        for r in data["results"]:
            processed_record = {
                "age_range": r.get("date_of_birth")[:4] if r.get("date_of_birth") else None,
                "region": r.get("zip_code")[:3] if r.get("zip_code") else None,
                "job_category": r.get("job_title"),
                "diagnosis": r.get("diagnosis_notes")
            }
            records.append(processed_record)

        # Respect API rate limits
        time.sleep(1)

    except requests.exceptions.RequestException as e:
        print("API connection error:", e)
        break

# --- Save function (mock for assignment) ---
def save_to_database(data):
    print(f"{len(data)} records processed and stored safely.")

save_to_database(records)