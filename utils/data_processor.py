def clean_and_validate_data(lines):
    total_records = 0
    invalid_records = 0
    valid_data = []

    for line in lines:
        parts = line.split('|')

        if parts[0] == "TransactionID":
            continue
        total_records +=1

        if len(parts) != 8:
            invalid_records += 1
            continue

        transaction_id, date, product_id, product_name, qty, price, customer_id, region = parts

        if not transaction_id.startswith('T'):
            invalid_records += 1
            continue

        if not customer_id or not region:
            invalid_records += 1
            continue

        product_name = product_name.replace(',', '')

        try:
            qty = int(qty)
            price = float(price.replace(',', ''))
        except:
            invalid_records += 1
            continue

        if qty <= 0 or price <= 0:
            invalid_records += 1
            continue

        valid_data.append({
            "transaction_id": transaction_id,
            "date": date,
            "product_id": product_id,
            "product_name": product_name,
            "quantity": qty,
            "unit_price": price,
            "customer_id": customer_id,
            "region": region
        })

    print(f"Total records parsed: {total_records}")
    print(f"Invalid records removed: {invalid_records}")
    print(f"Valid records after cleaning: {len(valid_data)}")

    return valid_data
