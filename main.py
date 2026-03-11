import re
import csv

# Configuration
input_file = 'fortigate_logs.log'
output_file = 'fortigate_logs.csv'

def parse_fortigate_log(line):
    # Regex to find key="value" or key=value patterns
    pattern = r'(\w+)=("(?:\\"|[^"])*"|\S+)'
    matches = re.findall(pattern, line)
    
    # Create a dictionary for the row, stripping quotes from values
    return {k: v.strip('"') for k, v in matches}

def main():
    all_logs = []
    headers = set()

    # 1. Read and parse the log file
    try:
        with open(input_file, 'r') as f:
            for line in f:
                if line.strip():
                    log_entry = parse_fortigate_log(line)
                    all_logs.append(log_entry)
                    headers.update(log_entry.keys())
    except FileNotFoundError:
        print(f"Error: {input_file} not found.")
        return

    # 2. Sort headers (optional, but helps with consistency)
    sorted_headers = sorted(list(headers))

    # 3. Write to CSV
    with open(output_file, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=sorted_headers)
        writer.writeheader()
        for log in all_logs:
            writer.writerow(log)

    print(f"Success! Converted {len(all_logs)} logs to {output_file}")

if __name__ == "__main__":
    main()
