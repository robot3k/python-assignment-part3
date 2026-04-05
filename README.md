# Part 3 — File I/O, APIs & Exception Handling

**Theme:** Product Explorer & Error-Resilient Logger | **Marks:** 25

## Setup

```bash
pip install requests
python3 part3_api_files.py
```

Requires an internet connection for Tasks 2–4 (API calls to `https://dummyjson.com`).

## Tasks Implemented

| Task | Description | Marks |
|------|-------------|-------|
| 1 | File Read & Write — write 5 lines, append 2, read back numbered, keyword search | 6 |
| 2 | API Integration — fetch 20 products (table), filter rating > 4.8, laptops category, POST | 8 |
| 3 | Exception Handling — `safe_divide`, `read_file_safe` with `finally`, robust API calls, input validation loop | 7 |
| 4 | Error Logging — timestamped `error_log.txt` with `datetime.now()`, two triggered entries | 4 |

## Generated Files (commit these to your repo)

| File | Contents |
|------|----------|
| `python_notes.txt` | 7 lines of Python notes (5 written + 2 appended) |
| `error_log.txt` | Timestamped error entries from ConnectionError and 404 triggers |

## Important Notes

- **HTTP 404 vs Python exceptions:** A `404` response is detected via `response.status_code`, _not_ via `try/except`. It is logged manually inside an `if` block.  
- **Timeout:** Every `requests.get()` and `requests.post()` passes `timeout=5` so a `Timeout` exception can be raised and caught.
- The input validation loop (Task 3D) uses **simulated inputs** so the script is non-interactive. Replace with `input()` for live use.
