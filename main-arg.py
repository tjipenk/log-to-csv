import re
import csv
import argparse
import sys

def parse_line(line):
    """Extracts key-value pairs from a log line."""
    pattern = r'(\w+)=("(?:\\"|[^"])*"|\S+)'
    matches = re.findall(pattern, line)
    return {k: v.strip('"') for k, v in matches}

def get_headers(input_path):
    """Scans the file once to find all unique keys for CSV columns."""
    headers = set()
    with open(input_path, 'r') as f:
        for line in f:
            entry = parse_line(line)
            headers.update(entry.keys())
    return sorted(list(headers))

def main():
    parser = argparse.ArgumentParser(description="Convert Fortigate KVP logs to CSV.")
    parser.add_argument("input", help="Path to the raw .log file")
    parser.add_argument("-o", "--output", help="Path for the output .csv file (default: output.csv)", default="output.csv")
    
    args = parser.parse_args()

    print(f"[*] Analyzing headers in {args.input}...")
    headers = get_headers(args.input)
    
    if not headers:
        print("[-] No valid log entries found.")
        sys.exit(1)

    print(f"[*] Found {len(headers)} unique fields. Converting...")

    with open(args.input, 'r') as infile, open(args.output, 'w', newline='') as outfile:
        writer = csv.DictWriter(outfile, fieldnames=headers)
        writer.writeheader()
        
        count = 0
        for line in infile:
            if line.strip():
                row = parse_line(line)
                writer.writerow(row)
                count += 1
                
    print(f"[+] Done! {count} rows written to {args.output}")

if __name__ == "__main__":
    main()
