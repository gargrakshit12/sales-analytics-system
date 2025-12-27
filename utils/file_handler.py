def read_sales_file(filepath):
    records = []
    with open(filepath, 'r', encoding='latin-1') as file:
        for line in file:
            line = line.strip()
            if line:
                records.append(line)
    return records

# Q2 – Task 1.1
def read_sales_data(filename):
    lines = []
    encodings = ["utf-8", "latin-1", "cp1252"]

    for enc in encodings:
        try:
            with open(filename, "r", encoding=enc) as file:
                for line in file:
                    line = line.strip()
                    if line:
                        lines.append(line)
            break
        except:
            continue

    return lines[1:]  # skipping header


# Q2 – Task 1.2
def parse_transactions(raw_lines):
    transactions = []

    for line in raw_lines:
        parts = line.split("|")
        if len(parts) != 8:
            continue

        tid, date, pid, pname, qty, price, cid, region = parts

        pname = pname.replace(",", "")
        price = price.replace(",", "")

        try:
            qty = int(qty)
            price = float(price)
        except:
            continue

        if qty <= 0 or price <= 0:
            continue
        if not cid or not region:
            continue
        if not tid.startswith("T"):
            continue

        transactions.append({
            "TransactionID": tid,
            "Date": date,
            "ProductID": pid,
            "ProductName": pname,
            "Quantity": qty,
            "UnitPrice": price,
            "CustomerID": cid,
            "Region": region
        })

    return transactions

# Q2 – Task 1.3
def validate_and_filter(transactions, region=None, min_amount=None, max_amount=None):
    valid = []
    invalid = 0

    for t in transactions:
        amount = t["Quantity"] * t["UnitPrice"]

        if not t["ProductID"].startswith("P"):
            invalid += 1
            continue
        if not t["CustomerID"].startswith("C"):
            invalid += 1
            continue

        if region and t["Region"] != region:
            continue
        if min_amount and amount < min_amount:
            continue
        if max_amount and amount > max_amount:
            continue

        valid.append(t)

    summary = {
        "total_input": len(transactions),
        "invalid": invalid,
        "final_count": len(valid)
    }

    return valid, invalid, summary


