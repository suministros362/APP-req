import requests
import json

# Test 1: Get all articles
print("=" * 50)
print("TEST 1: Getting all articles...")
print("=" * 50)
response = requests.get("http://localhost:8000/api/articulos/")
if response.status_code == 200:
    articles = response.json()
    print(f"✓ Got {len(articles)} articles")
    if articles:
        for article in articles[:3]:
            print(f"  - ID: {article.get('id')}, Código: {article.get('codigo_sum')}")
else:
    print(f"✗ Error: {response.status_code}")

# Test 2: Check health
print("\n" + "=" * 50)
print("TEST 2: Checking API health...")
print("=" * 50)
response = requests.get("http://localhost:8000/health")
if response.status_code == 200:
    print("✓ API is healthy")
else:
    print(f"✗ Error: {response.status_code}")

print("\n✓ API tests completed!")
