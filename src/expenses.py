from datetime import date

def parse_line(line):
    parts = line.split("|")
    clean_parts = [n.strip() for n in parts]
    # a good line has 4 parts
    if len (clean_parts) != 4:
        raise ValueError(f"Expected 4 parts, got {len (clean_parts)}")
    date_str = clean_parts[0]
    try:
        parsed_date = date.fromisoformat(date_str)
    except ValueError:
        raise ValueError(f"Invalid date: {date_str}")    
    