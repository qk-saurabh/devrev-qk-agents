import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("DEVREV_API_KEY")
BASE_URL = os.getenv("DEVREV_BASE_URL")

if not API_KEY:
    raise Exception("❌ DEVREV_API_KEY not found in .env")

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

def check_api_health():
    url = f"{BASE_URL}/health"
    response = requests.get(url, headers=HEADERS)

    print("\n🔍 API Health Check")
    print("Status Code:", response.status_code)
    print("Response:", response.text)


def list_datasets():
    url = f"{BASE_URL}/datasets.list"
    response = requests.post(url, headers=HEADERS, json={})

    print("\n📦 Dataset List")
    print("Status Code:", response.status_code)

    if response.status_code == 200:
        data = response.json()
        for ds in data.get("datasets", []):
            print(f"- {ds.get('name')} ({ds.get('id')})")
    else:
        print(response.text)


def list_nodes():
    url = f"{BASE_URL}/nodes.list"
    payload = {
        "limit": 10
    }

    response = requests.post(url, headers=HEADERS, json=payload)

    print("\n🧠 Nodes Check")
    print("Status Code:", response.status_code)

    if response.status_code == 200:
        nodes = response.json().get("nodes", [])
        for node in nodes:
            print(f"- {node.get('display_name')} | type: {node.get('type')}")
    else:
        print(response.text)


if __name__ == "__main__":
    check_api_health()
    list_datasets()
    list_nodes()