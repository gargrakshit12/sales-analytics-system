def read_sales_file(filepath):
    records = []
    with open(filepath, 'r', encoding='latin-1') as file:
        for line in file:
            line = line.strip()
            if line:
                records.append(line)
    return records
