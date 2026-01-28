import re
from pathlib import Path

# Regex patterns for IPv4 and IPv6
IPV4_PATTERN = re.compile(r"""
    ^
    (?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}
    (?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)
    $
""", re.VERBOSE)

IPV6_PATTERN = re.compile(r"""
    ^
    (?:(?:[A-F0-9]{1,4}):){7}[A-F0-9]{1,4}$
""", re.VERBOSE | re.IGNORECASE)


def is_valid_ip(ip: str) -> bool:
    """Check if the string is a valid IPv4 or IPv6 address."""
    return bool(IPV4_PATTERN.match(ip)) or bool(IPV6_PATTERN.match(ip))


def filter_ips(input_file: Path, output_file: Path):
    """Filter valid IPs from input file and write them to output file."""
    valid_ips = []

    with input_file.open("r") as infile:
        for line in infile:
            ip = line.strip()
            if is_valid_ip(ip):
                valid_ips.append(ip)

    with output_file.open("w") as outfile:
        outfile.write("\n".join(valid_ips))

    print(f"✅ Filtering complete. {len(valid_ips)} valid IPs saved to {output_file}")


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parents[1]
    input_file = base_dir / "data" / "input.txt"
    output_file = base_dir / "data" / "valid_ips.txt"

    filter_ips(input_file, output_file)
