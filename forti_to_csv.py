import re
import csv
import argparse
import sys

def parse_line(line):
    """
    Extracts key-value pairs from a log line.
    Returns a dictionary.
    """
    pattern = r'(\w+)=("(?:\\"|[^"])*"|\S+)'
    matches = re.findall(pattern, line)
    # Using a standard dict; Python 3.7+ preserves insertion order
    return {k: v.strip('"') for k, v in matches}

def get_ordered_headers(input_path):
    """
    Scans the file once to collect all unique keys in the order 
     they first appear across all log lines.
    """
    headers = {}
    with open(input_path, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            if not line.strip():
                continue
            entry = parse_line(line)
            # dict.fromkeys updates the dictionary with new keys 
            # while keeping existing ones in their original position.
            headers.update(dict.fromkeys(entry.keys()))
    return list(headers.keys())

def main():
    parser = argparse.ArgumentParser(description="Convert Fortigate logs to CSV while preserving key order.")
    parser.add_argument("input", help="Path to the source .log file")
    parser.add_argument("-o", "--output", help="Output .csv file path", default=None)
    
    args = parser.parse_args()

    if args.output is None:
        args.output = f"{args.input.rsplit('.', 1)[0]}.csv"

    print(f"[*] Scanning {args.input} for field ordering...")
    
    try:
        # 1. Get headers in the order they appear
        headers = get_ordered_headers(args.input)
        
        if not headers:
            print("[-] No valid data found in the log file.")
            return

        print(f"[*] Found {len(headers)} unique fields. Writing to CSV...")

        # 2. Process and write the CSV
        with open(args.input, 'r', encoding='utf-8', errors='ignore') as infile:
            with open(args.output, 'w', newline='', encoding='utf-8') as outfile:
                writer = csv.DictWriter(outfile, fieldnames=headers)
                writer.writeheader()
                
                count = 0
                for line in infile:
                    if line.strip():
                        row = parse_line(line)
                        writer.writerow(row)
                        count += 1
                        
        print(f"[+] Success! {count} rows written to '{args.output}'.")

    except FileNotFoundError:
        print(f"[-] Error: File '{args.input}' not found.")
    except Exception as e:
        print(f"[-] An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
