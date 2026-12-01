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
    amount_str = clean_parts[2]       
    try:
        amount = float(amount_str.replace(",", ""))
    except ValueError:
        raise ValueError(f"Invalid amount: {amount_str}") 
    merchant = clean_parts[1]
    category = clean_parts[3].lower()
    return {
        "date": parsed_date,
        "merchant": merchant,
        "amount": amount,
        "category": category,
    }   

def process_text(text):
    valid_records = []
    errors = [] 
    lines = text.splitlines() 
    for line_number, line in enumerate(lines, start=1 ):
        if not line.strip():
            continue
        try:
            record = parse_line(line)
            valid_records.append(record)
        except ValueError as e:
            errors.append((line_number, str(e)))    
    return valid_records, errors

def summarize(records):
    totals = {}
    for record in records:
        category = record["category"]
        amount = record["amount"]
        totals[category] = totals.get(category, 0) + amount
    for category in totals:
        totals[category] = round(totals[category], 2)    
    return totals    

if __name__ == "__main__":
    RAW = """
2026-11-01 | Daraz | 4,500.00 | shopping
2026-11-01 | Foodpanda | 1250.50 | food
2026-11-02 | Careem | 800 | transport
2026-11-02 | Netflix | abc | entertainment

2026-11-03 | Imtiaz Store | 3,200.75 |  Food
2026-11-03 | Unknown
2026-11-04 | Careem | 650.25 | Transport
2026-13-05 | Daraz | 1,000 | shopping
"""
    records, errors = process_text(RAW)
    print(len(records), "valid,", len(errors), "errors")
    totals = summarize(records)
    for category, total in sorted(totals.items(), key=lambda item: item[1], reverse=True):
        print(f"{category}: {total}")
    print("Errors:")
    for line_number, message in errors:
        print(f"line {line_number}: {message}")