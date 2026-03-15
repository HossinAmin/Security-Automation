'''
Docstring for bypass403
This script is for bypassin 403 forbidden errors on web servers.
The goal is to automate testing all approaches to bypass it including but not limited to:
1. Headers 
2. Path normalization -- done
3. HTTP Methods -- done 
4. User Agents -- done
5. Other headers such as Content-Type -- done 
6. Append IP addresses -- next step
7. Optimize code. -- partially done;
8. ASN/Geo
9. Refererer Headers
10. Test on valid valid scenarios. -- next step.
12. Send them via burp? -- done
13. Tailor the args to be more customizable (e.g., if the user does not want to add these lists);--> next step.
14. Try to conquer it if some of the methods or techniques does not make difference. -- next step.
15. Add auth header and see if it makes difference (403 test instead of 401) -- done
16. Display the request arch (to make sure it is structured correctly). -- next step.
17 leveraging `curl` command to perform requests with different techniques.
'''
import requests
import sys
import os
from payloads import *
from agents import AGENTS
from itertools import product
from utils import ReportWriter


# Payloads are now imported directly from payloads.py and agents.py
if len(sys.argv) < 2:
    print(f"[!] Incorrect number of arguments.")
    print(f"[!] Usage: {sys.argv[0]} <full_target_url> <auth token>[optional]")
    sys.exit(1)

agents = AGENTS
forwarded_headers = FORWARDED_HEADERS
ips = IPS


splited_url = sys.argv[1].split('/')
last_segment= splited_url[-1]

def test_case(method, url, headers, auth=None):
    
    return {
        "method": method,
        "url": url,
        "headers": headers,
        "auth": auth
    }


def generate_test_case():

    for char in PATH_NORM:
        
        if (char == ''):
            modified_url = sys.argv[1]
        else:
            modified_url = '/'.join(splited_url[:-1] + [char] + [last_segment])
        
        print(f"[*] Trying URL: {modified_url}")

        for combination in product(agents, CONTENT_TYPES, forwarded_headers, ips, HTTP_METHODS):
           
            agent, content_type, forwarded_header, ip, method = combination

            headers = {
                "User-Agent": agent.strip(),
                "Content-Type": content_type.strip(),
                "Forwarded_header": forwarded_header.strip(),
                "ip": ip.strip()
            }

            if len(sys.argv) > 2 and sys.argv[2]:
                headers["Authorization"] = sys.argv[2].strip()
            
            yield test_case(method.strip(), modified_url, headers=headers)


    print(f"[*] Finished appending results to the file. ")


def send_request():

    report = ReportWriter(sys.argv[1])
    print(f"[*] Report: {report.file_path}")
    attempt = 0

    for i in generate_test_case():
        attempt += 1

        request_headers = {
            "Content-Type": i["headers"]["Content-Type"],
            i["headers"]["Forwarded_header"]:i["headers"]["ip"],
            "User-Agent": i["headers"]["User-Agent"],
        }
        if "Authorization" in i["headers"]:
            request_headers["Authorization"] = i["headers"]["Authorization"]

        response = requests.request(i["method"],i["url"], headers=request_headers, verify=False)

        status = response.status_code
        body = response.text.strip() if response.text else ""
        if len(body) > 300:
            body = body[:300] + "..."

        result = {
            "attempt": attempt,
            "status_code": status,
            "url": i["url"],
            "method": i["method"],
            "user_agent": i["headers"]["User-Agent"],
            "content_type": i["headers"]["Content-Type"],
            "forwarded_header": i["headers"]["Forwarded_header"],
            "ip": i["headers"]["ip"],
            "response_body": body
        }

        report.add_result(result)

        if status == 403:
            print(f"[-] Attempt #{attempt} | {i['method']} | Status: {status} | {i['url']}")
        else:
            print(f"[+] Attempt #{attempt} | {i['method']} | Status: {status} | {i['url']} << BYPASS")

    print(f"\n[*] Report saved: {report.file_path}")
    print(f"[*] Total: {attempt} | Bypassed: {report.report['bypassed_count']} | Failed: {report.report['failed_count']}")


send_request()
