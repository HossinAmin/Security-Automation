# Security-Automation

An automated security testing toolkit for web application vulnerability assessment. Currently features a comprehensive HTTP 403 Forbidden bypass scanner that tests multiple bypass techniques through combinatorial analysis.

> **Disclaimer:** This tool is intended for authorized security testing and educational purposes only. Always obtain proper authorization before testing any system you do not own.

## Features

- **403 Bypass Scanner** - Automated testing of multiple techniques to bypass HTTP 403 Forbidden responses:
  - Path normalization and traversal techniques (13 variations)
  - HTTP method switching (GET, POST, DELETE, HEAD, OPTIONS, PATCH)
  - User-Agent spoofing (2,400+ agents)
  - Content-Type header manipulation (7 types)
  - IP spoofing via forwarding headers (19 header types)
  - Optional authorization token injection
  - Streaming JSON output — results are saved as you go, so interrupting the scan preserves all data collected so far
  - HTML report viewer with collapsible sections, search/filter, and expandable details

## Project Structure

```
Security-Automation/
├── Web/
│   ├── bypass_403/
│   │   ├── scanner.py       # Main bypass scanner logic
│   │   ├── payloads.py      # HTTP methods, path variations, content types, headers, IPs
│   │   ├── agents.py        # User-Agent wordlist (2,454 entries)
│   │   ├── utils.py         # ReportWriter for streaming JSON output
│   │   └── report.html      # HTML viewer for JSON reports
│   └── scan_results/        # Scan output directory (JSON reports)
├── core/                    # Core module (under development)
└── main.py                  # Entry point (under development)
```

## Requirements

- Python 3.x
- `requests` library

## Installation

```bash
git clone https://github.com/kholoud-ahmed-x/Automation.git
cd Automation
pip install requests
```

## Usage

### 403 Bypass Scanner

```bash
cd Web/bypass_403
python scanner.py <target_url> [auth_token]
```

**Arguments:**

| Argument     | Required | Description                                          |
|--------------|----------|------------------------------------------------------|
| `target_url` | Yes      | Full URL to test (e.g., `http://example.com/admin`)  |
| `auth_token` | No       | Authorization token (e.g., `Bearer token123`)        |

All payloads (user agents, forwarding headers, IPs, HTTP methods, content types, path variations) are built into the Python modules and imported directly — no external wordlist files needed.

**Examples:**

```bash
# Basic scan
python scanner.py http://example.com/admin

# With authorization token
python scanner.py http://example.com/admin "Bearer eyJhbG..."
```

The scan can be safely interrupted with `Ctrl+C` at any time — the JSON report will contain all results collected up to that point.

### Viewing Reports

Scan results are saved as timestamped JSON files in `Web/scan_results/` (e.g., `bypass_403_2026-03-15_19-48-59.json`).

To view a report, open `Web/bypass_403/report.html` in your browser and load the JSON file. The viewer provides:

- **Stats overview** — total attempts, bypassed count, failed count
- **Bypassed section** (expanded by default) — all non-403 responses, grouped and collapsible
- **Failed section** (collapsed by default) — all 403 responses
- **Search/filter** — filter results by method, status code, header, etc.
- **Expandable details** — click "Details" on any row to see full user-agent, content-type, and response body

A sample report is included at `Web/scan_results/sample_report.json` to try the viewer without running a scan.

### Terminal Output

While running, the scanner prints live status for each attempt:

```
[*] Report: .../scan_results/bypass_403_2026-03-15_19-48-59.json
[*] Trying URL: http://example.com/admin
[-] Attempt #1 | GET | Status: 403 | http://example.com/admin
[-] Attempt #2 | POST | Status: 403 | http://example.com/admin
[+] Attempt #5 | OPTIONS | Status: 200 | http://example.com/admin << BYPASS
```

- `[-]` = failed (403)
- `[+] << BYPASS` = non-403 response (potential bypass)

## How It Works

The scanner uses a combinatorial approach, generating test cases from the Cartesian product of:

1. **Path normalization** - Appends traversal sequences to the target URL (e.g., `/../`, `/%2e/`, `/%00`)
2. **HTTP methods** - Tries each method against the endpoint
3. **User-Agents** - Cycles through agents to bypass UA-based filtering
4. **Content-Types** - Varies the Content-Type header
5. **Forwarding headers** - Injects headers like `X-Forwarded-For`, `X-Client-IP`, `True-Client-IP` with spoofed IPs

Successful bypasses are identified by reviewing the results for non-403 responses.

## Roadmap

- [ ] ASN/Geolocation-based testing
- [ ] Referrer header bypass techniques
- [ ] Configurable command-line arguments
- [ ] Pattern identification in successful bypasses
- [ ] cURL-based alternate request methods
- [ ] Additional scanner modules

## Contributing

Contributions are welcome. Please open an issue or submit a pull request.

## License

This project is for educational and authorized testing purposes only. Use responsibly.
