# part3_api_files.py
# Assignment Part 3 - File I/O, APIs & Exception Handling
# Theme : Product Explorer & Error-Resilient Logger
#
# uses the free dummyjson api - no signup or key needed
# install requests first if you havent: pip install requests

import requests
from datetime import datetime


# ─────────────────────────────────────────────────────────────────────
# logging helper - defined up here so tasks 2 and 3 can both use it
# ─────────────────────────────────────────────────────────────────────

LOG_FILE = "error_log.txt"

def log_error(context, error_type, message):
    """writes a timestamped error line to error_log.txt in append mode"""
    ts    = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{ts}] ERROR in {context}: {error_type} — {message}\n"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(entry)
    print(f"  logged: {entry.strip()}")


# ─────────────────────────────────────────────────────────────────────
# TASK 1  -  File Read & Write Basics
# ─────────────────────────────────────────────────────────────────────

print("=" * 60)
print("TASK 1 - File Read & Write Basics")
print("=" * 60)

NOTES_FILE = "python_notes.txt"

# Part A - Write the 5 notes to the file
# using 'w' mode which overwrites if file already exist
notes = [
    "Topic 1: Variables store data. Python is dynamically typed.",
    "Topic 2: Lists are ordered and mutable.",
    "Topic 3: Dictionaries store key-value pairs.",
    "Topic 4: Loops automate repetitive tasks.",
    "Topic 5: Exception handling prevents crashes.",
]

with open(NOTES_FILE, "w", encoding="utf-8") as f:
    for line in notes:
        f.write(line + "\n")
print(f"\n  File written successfully.")

# now append two more lines using 'a' mode
extra = [
    "Topic 6: Functions make code reusable and easier to read.",
    "Topic 7: List comprehensions are a clean way to build lists in one line.",
]
with open(NOTES_FILE, "a", encoding="utf-8") as f:
    for line in extra:
        f.write(line + "\n")
print(f"  Lines appended.")

# Part B - Read the file back and print it numbered
print(f"\n  -- Contents of {NOTES_FILE} --")
with open(NOTES_FILE, "r", encoding="utf-8") as f:
    all_lines = f.readlines()

for i, line in enumerate(all_lines, 1):
    print(f"  {i}. {line.rstrip()}")

print(f"\n  Total lines : {len(all_lines)}")

# keyword search - simulated input for non interactive run
keyword = "python"
print(f"\n  Searching for keyword: '{keyword}'")
matches = [l.rstrip() for l in all_lines if keyword.lower() in l.lower()]
if matches:
    for m in matches:
        print(f"  > {m}")
else:
    print(f"  No lines contain '{keyword}'.")


# ─────────────────────────────────────────────────────────────────────
# TASK 2  -  API Integration
# ─────────────────────────────────────────────────────────────────────

print("\n" + "=" * 60)
print("TASK 2 - API Integration (dummyjson.com)")
print("=" * 60)

BASE = "https://dummyjson.com"


def fetch_products(limit=20):
    """step 1 - fetch products and print a formatted table"""
    url = f"{BASE}/products?limit={limit}"
    try:
        resp = requests.get(url, timeout=5)
        if resp.status_code != 200:
            log_error("fetch_products", "HTTPError", f"{resp.status_code} for {url}")
            return []
        products = resp.json().get("products", [])

        # print the table header then each product row
        print(f"\n  {'#':<4}  {'Title':<30}  {'Category':<18}  {'Price':>8}  {'Rating':>6}")
        print("  " + "-" * 72)
        for p in products:
            print(f"  {p['id']:<4}  {p['title'][:28]:<30}  {p['category'][:16]:<18}  "
                  f"${p['price']:>7.2f}  {p['rating']:>6.2f}")
        return products

    except requests.exceptions.ConnectionError as e:
        print("  Connection failed. Please check your internet.")
        log_error("fetch_products", "ConnectionError", str(e))
        return []
    except requests.exceptions.Timeout:
        print("  Request timed out. Try again later.")
        log_error("fetch_products", "Timeout", f"GET {url}")
        return []
    except Exception as e:
        print(f"  Something went wrong: {e}")
        log_error("fetch_products", type(e).__name__, str(e))
        return []


def filter_and_sort(products):
    """step 2 - filter rating above 4.8, sort by price descending"""
    filtered = [p for p in products if p["rating"] > 4.8]
    filtered.sort(key=lambda p: p["price"], reverse=True)
    print(f"\n  -- Products with rating > 4.8 (sorted by price) --")
    if not filtered:
        print("  No products matched the filter.")
        return
    print(f"  {'Title':<30}  {'Price':>8}  {'Rating':>6}")
    print("  " + "-" * 50)
    for p in filtered:
        print(f"  {p['title'][:28]:<30}  ${p['price']:>7.2f}  {p['rating']:>6.2f}")


def fetch_laptops():
    """step 3 - fetch all products in the laptops category"""
    url = f"{BASE}/products/category/laptops"
    try:
        resp = requests.get(url, timeout=5)
        if resp.status_code != 200:
            log_error("fetch_laptops", "HTTPError", f"{resp.status_code} for {url}")
            return
        laptops = resp.json().get("products", [])
        print(f"\n  -- Laptops ({len(laptops)} found) --")
        for lp in laptops:
            print(f"  {lp['title']:<38}  ${lp['price']:.2f}")
    except requests.exceptions.ConnectionError as e:
        print("  Connection failed. Please check your internet.")
        log_error("fetch_laptops", "ConnectionError", str(e))
    except requests.exceptions.Timeout:
        print("  Request timed out. Try again later.")
        log_error("fetch_laptops", "Timeout", f"GET {url}")
    except Exception as e:
        print(f"  Something went wrong: {e}")
        log_error("fetch_laptops", type(e).__name__, str(e))


def post_new_product():
    """step 4 - POST a new product (dummyjson simulates this, nothing actually stored)"""
    url     = f"{BASE}/products/add"
    payload = {"title": "My Custom Product", "price": 99.99}
    try:
        resp = requests.post(url, json=payload, timeout=5)
        print(f"\n  -- POST /products/add --")
        print(f"  Status  : {resp.status_code}")
        print(f"  Response: {resp.json()}")
        print("  Note: dummyjson is a mock API so nothing is actually saved on the server.")
    except requests.exceptions.ConnectionError as e:
        print("  Connection failed. Please check your internet.")
        log_error("post_new_product", "ConnectionError", str(e))
    except requests.exceptions.Timeout:
        print("  Request timed out. Try again later.")
        log_error("post_new_product", "Timeout", f"POST {url}")
    except Exception as e:
        print(f"  Something went wrong: {e}")
        log_error("post_new_product", type(e).__name__, str(e))


products = fetch_products(limit=20)
filter_and_sort(products)
fetch_laptops()
post_new_product()


# ─────────────────────────────────────────────────────────────────────
# TASK 3  -  Exception Handling
# ─────────────────────────────────────────────────────────────────────

print("\n" + "=" * 60)
print("TASK 3 - Exception Handling")
print("=" * 60)


# Part A - safe divide
def safe_divide(a, b):
    """divides a by b, catches ZeroDivisionError and TypeError"""
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input types"


print("\n  -- Part A : safe_divide --")
print(f"  safe_divide(10, 2)     = {safe_divide(10, 2)}")
print(f"  safe_divide(10, 0)     = {safe_divide(10, 0)}")
print(f"  safe_divide('ten', 2)  = {safe_divide('ten', 2)}")


# Part B - guarded file reader
def read_file_safe(filename):
    """tries to read a file, handles FileNotFoundError gracefully
    the finally block always runs regardless of success or failure"""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read()
        print(f"  '{filename}' read successfully.")
        return content
    except FileNotFoundError:
        print(f"  Error: File '{filename}' not found.")
        return None
    finally:
        # this will print no matter what - success or failure
        print("  File operation attempt complete.")


print("\n  -- Part B : read_file_safe --")
content = read_file_safe(NOTES_FILE)
if content:
    print(f"  (first 80 chars) : {content[:80].strip()}...")

print()
read_file_safe("ghost_file.txt")  # this should fail gracefully


# Part C - robust API calls are already handled inside the functions in task 2
# every requests.get() and requests.post() call is inside a try-except block
# that handles ConnectionError, Timeout, and a generic Exception catch


# Part D - input validation loop
print("\n  -- Part D : Product Lookup Loop --")
print("  (using simulated inputs: 5, 999, -1, 'abc', 'quit')\n")

sim_inputs = ["5", "999", "-1", "abc", "quit"]

for sim in sim_inputs:
    print(f"  Enter a product ID to look up (1-100), or 'quit' to exit: {sim}")

    if sim.lower() == "quit":
        print("  Exiting.\n")
        break

    # validate - must be an integer between 1 and 100
    try:
        pid = int(sim)
        if not (1 <= pid <= 100):
            raise ValueError("range error")
    except ValueError:
        print(f"  '{sim}' is not a valid ID. Please enter an integer between 1 and 100.\n")
        continue

    url = f"{BASE}/products/{pid}"
    try:
        resp = requests.get(url, timeout=5)
        if resp.status_code == 404:
            print(f"  Product not found.\n")
            log_error("lookup_product", "HTTPError", f"404 Not Found for product ID {pid}")
        elif resp.status_code == 200:
            p = resp.json()
            print(f"  Found: {p['title']} - ${p['price']}\n")
        else:
            print(f"  Unexpected status code: {resp.status_code}\n")
    except requests.exceptions.ConnectionError as e:
        print("  Connection failed. Please check your internet.\n")
        log_error("lookup_product", "ConnectionError", str(e))
    except requests.exceptions.Timeout:
        print("  Request timed out. Try again later.\n")
        log_error("lookup_product", "Timeout", f"GET {url}")
    except Exception as e:
        print(f"  Something went wrong: {e}\n")
        log_error("lookup_product", type(e).__name__, str(e))


# ─────────────────────────────────────────────────────────────────────
# TASK 4  -  Logging to File
# ─────────────────────────────────────────────────────────────────────

print("\n" + "=" * 60)
print("TASK 4 - Logging to File")
print("=" * 60)

# trigger 1 - intentionally hit an unreachable URL to cause a ConnectionError
print("\n  [trigger 1] hitting an unreachable host to force ConnectionError...")
try:
    requests.get("https://this-host-does-not-exist-xyz.com/api", timeout=5)
except requests.exceptions.ConnectionError:
    print("  Connection failed as expected.")
    log_error("fetch_products", "ConnectionError", "No connection could be made")
except requests.exceptions.Timeout:
    log_error("fetch_products", "Timeout", "Unreachable host timed out")
except Exception as e:
    log_error("fetch_products", type(e).__name__, str(e))

# trigger 2 - request product ID 999 which doesnt exist
# important: 404 is NOT a python exception - we check status_code manually
print("\n  [trigger 2] requesting product ID 999 (expecting a 404 response)...")
try:
    r = requests.get(f"{BASE}/products/999", timeout=5)
    if r.status_code != 200:
        print(f"  Product not found (status {r.status_code}).")
        log_error("lookup_product", "HTTPError", f"404 Not Found for product ID 999")
    else:
        print(f"  Unexpectedly found: {r.json().get('title')}")
except requests.exceptions.ConnectionError:
    print("  Connection failed.")
    log_error("lookup_product", "ConnectionError", "No connection to dummyjson")
except Exception as e:
    log_error("lookup_product", type(e).__name__, str(e))

# finally read and print the full log so its visible in output
print(f"\n  -- Contents of {LOG_FILE} --")
try:
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print(f"  Log file not found - no errors were logged yet.")

print("=" * 60)
print("Part 3 done.")
print("=" * 60)
