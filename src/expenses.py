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