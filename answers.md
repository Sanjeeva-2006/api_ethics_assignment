### Violation 1: Hardcoded API Key

**Problem:**
The API key is directly written in the code, which is not safe. If this code is shared publicly (for example, on GitHub), anyone can see and misuse the key. This can lead to unauthorized access and may also violate the API provider’s usage policies.

**Fix:**
A better approach is to store the API key in an environment variable instead of hardcoding it. This keeps sensitive information secure and prevents accidental exposure.

```python
import requests
import os

API_URL = "https://healthstats-api.example.com/records"
API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise ValueError("API key not found")

records = []
for page in range(1, 101):
    response = requests.get(API_URL, params={"page": page, "key": API_KEY})
    data = response.json()
    records.extend(data["results"])
