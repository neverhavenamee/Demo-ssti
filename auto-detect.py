import requests
import argparse
import sys
from concurrent.futures import ThreadPoolExecutor

# Payloads for different template engines
PAYLOADS = {
    "Twig (PHP) / Jinja2 (Python)": "{{7*7}}",
    "FreeMarker (Java)": "${7*7}",
    "Thymeleaf (Java)": "[[$7*7]]",
    "Go Template (Go)": "{{= 7*7}}",
    "JSF / Velocity (Java)": "#{7*7}",
    "Razor (.NET)": "@{7*7}",
    "ERB (Ruby)": "<%= 7*7 %>",
}

found_vulnerability = False

def check_vulnerability(url, method, param_name, payload, engine_name, session):
    """
    Sends a single request with a specific payload to test for SSTI.
    """
    global found_vulnerability
    # If a vulnerability is already found by another thread, stop
    if found_vulnerability:
        return None

    try:
        test_data = {param_name: payload}
        
        if method == 'GET':
            response = session.get(url, params=test_data, timeout=5)
        else: # POST
            response = session.post(url, data=test_data, timeout=5)

        # Check if the expression '7*7' was evaluated to '49'
        if "49" in response.text:
            found_vulnerability = True 
            return {
                "engine": engine_name,
                "payload": payload,
                "param": param_name,
                "url": response.url  # Use response.url to show the exact URL queried (with params)
            }
            
    except requests.exceptions.RequestException as e:
        # Ignore connection errors, timeouts, etc.
        pass
    except Exception as e:
        # Print other unexpected errors
        print(f"Unknown error: {e}", file=sys.stderr)

    return None

def main():
    global found_vulnerability
    parser = argparse.ArgumentParser(description="SSTI Detector - Check for Template Injection vulnerabilities")
    
    parser.add_argument("-u", "--url", required=True, help="Target URL to check (e.g., 'http://example.com/search.php')")
    parser.add_argument("-p", "--params", required=True, help="List of parameter names to test, separated by commas (e.g., 'q,user,id')")
    
    # Group for mutually exclusive method selection (GET or POST)
    method_group = parser.add_mutually_exclusive_group()
    method_group.add_argument("-P", "--post", action="store_true", help="Use POST method")
    method_group.add_argument("-G", "--get", action="store_true", default=True, help="Use GET method (default)")

    args = parser.parse_args()

    method = 'POST' if args.post else 'GET'
    param_names = [p.strip() for p in args.params.split(',')]

    print(f"[*] Starting scan on URL: {args.url}")
    print(f"[*] Method: {method}")
    print(f"[*] Testing parameters: {', '.join(param_names)}\n")

    # Use a session to persist connections
    session = requests.Session()
    session.headers.update({
        "User-Agent": "SSTIDetectorScript/1.0"
    })

    # Create a list of all tasks to be executed
    tasks = []
    for param_name in param_names:
        for engine_name, payload in PAYLOADS.items():
            tasks.append((args.url, method, param_name, payload, engine_name, session))

    # Run checks in parallel using a thread pool
    with ThreadPoolExecutor(max_workers=10) as executor:
        # Submit all tasks
        futures = [executor.submit(check_vulnerability, *task) for task in tasks]
        
        # Process results as they complete
        for future in futures:
            result = future.result()
            if result:
                # If a vulnerability is found, print details
                print("---" * 15)
                print(f"[+] Potential SSTI vulnerability found!")
                print(f"  > Engine:   {result['engine']}")
                print(f"  > Parameter:  {result['param']}")
                print(f"  > Payload:    {result['payload']}")
                print(f"  > Sent URL: {result['url']}")
                print("---" * 15)
                
                # Stop all other running threads
                executor.shutdown(wait=False, cancel_futures=True)
                return

    # If the loop finishes without finding anything
    if not found_vulnerability:
        print("[-] No signs of SSTI vulnerability found with the given payloads.")

if __name__ == "__main__":
    main()