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

def parse_transactions(raw_lines):
    transactions = []

    for line in raw_lines:
        parts = line.strip().split('|')

        if len(parts) != 8:
            continue

        try:
            transaction = {
                "TransactionID": parts[0],
                "Date": parts[1],
                "ProductID": parts[2],
                "ProductName": parts[3].replace(',', ''),  # handle commas in name
                "Quantity": int(parts[4].replace(',', '')),
                "UnitPrice": float(parts[5].replace(',', '')),
                "CustomerID": parts[6],
                "Region": parts[7]
            }

            transactions.append(transaction)

        except ValueError:
            # skip invalid numeric rows
            continue

    return transactions


# Ques 3 Task 2.1(a)
def calculate_total_revenue(transactions):
    """
    I am calculating total revenue from all transactions.
    """
    total_revenue = 0

    for t in transactions:
        total_revenue += t["Quantity"] * t["UnitPrice"]

    return total_revenue

# Ques 3 Task 2.1(b)
def region_wise_sales(transactions):
    """
    I am calculating sales summary for each region.
    """
    region_data = {}
    total_sales = 0

    # first calculate total sales
    for t in transactions:
        total_sales += t["Quantity"] * t["UnitPrice"]

    # calculate region wise data
    for t in transactions:
        region = t["Region"]
        amount = t["Quantity"] * t["UnitPrice"]

        if region not in region_data:
            region_data[region] = {
                "total_sales": 0,
                "transaction_count": 0
            }

        region_data[region]["total_sales"] += amount
        region_data[region]["transaction_count"] += 1

    # calculate percentage
    for region in region_data:
        region_data[region]["percentage"] = round(
            (region_data[region]["total_sales"] / total_sales) * 100, 2
        )

    # sort by total_sales descending
    sorted_regions = dict(
        sorted(region_data.items(), key=lambda x: x[1]["total_sales"], reverse=True)
    )

    return sorted_regions


# Ques 3 Task 2.1(c)
def top_selling_products(transactions, n=5):
    """
    I am finding top selling products based on quantity sold.
    """
    product_data = {}

    for t in transactions:
        name = t["ProductName"]
        qty = t["Quantity"]
        revenue = t["Quantity"] * t["UnitPrice"]

        if name not in product_data:
            product_data[name] = {
                "quantity": 0,
                "revenue": 0
            }

        product_data[name]["quantity"] += qty
        product_data[name]["revenue"] += revenue

    # convert to list of tuples
    result = []
    for name, data in product_data.items():
        result.append((name, data["quantity"], data["revenue"]))

    # sort by quantity descending
    result.sort(key=lambda x: x[1], reverse=True)

    return result[:n]


# Ques 3 Task 2.1(d)
def customer_analysis(transactions):
    """
    I am analyzing purchase pattern of customers.
    """
    customer_data = {}

    for t in transactions:
        cid = t["CustomerID"]
        amount = t["Quantity"] * t["UnitPrice"]

        if cid not in customer_data:
            customer_data[cid] = {
                "total_spent": 0,
                "purchase_count": 0,
                "products": set()
            }

        customer_data[cid]["total_spent"] += amount
        customer_data[cid]["purchase_count"] += 1
        customer_data[cid]["products"].add(t["ProductName"])

    # prepare final output
    result = {}
    for cid, data in customer_data.items():
        avg_order = data["total_spent"] / data["purchase_count"]

        result[cid] = {
            "total_spent": data["total_spent"],
            "purchase_count": data["purchase_count"],
            "avg_order_value": round(avg_order, 2),
            "products_bought": list(data["products"])
        }

    # sort by total_spent descending
    result = dict(
        sorted(result.items(), key=lambda x: x[1]["total_spent"], reverse=True)
    )

    return result

# Ques 3 Task 2.2(a)
def daily_sales_trend(transactions):
    """
    I am analyzing sales trend day-wise.
    """
    daily_data = {}

    for t in transactions:
        date = t["Date"]
        amount = t["Quantity"] * t["UnitPrice"]

        if date not in daily_data:
            daily_data[date] = {
                "revenue": 0,
                "transaction_count": 0,
                "customers": set()
            }

        daily_data[date]["revenue"] += amount
        daily_data[date]["transaction_count"] += 1
        daily_data[date]["customers"].add(t["CustomerID"])

    # format output
    result = {}
    for date in sorted(daily_data.keys()):
        result[date] = {
            "revenue": daily_data[date]["revenue"],
            "transaction_count": daily_data[date]["transaction_count"],
            "unique_customers": len(daily_data[date]["customers"])
        }

    return result


# Ques 3 Task 2.2(b)
def find_peak_sales_day(transactions):
    """
    I am finding the date with highest total revenue.
    """
    daily_revenue = {}

    for t in transactions:
        date = t["Date"]
        amount = t["Quantity"] * t["UnitPrice"]

        if date not in daily_revenue:
            daily_revenue[date] = {
                "revenue": 0,
                "count": 0
            }

        daily_revenue[date]["revenue"] += amount
        daily_revenue[date]["count"] += 1

    peak_date = None
    max_revenue = 0
    max_count = 0

    for date, data in daily_revenue.items():
        if data["revenue"] > max_revenue:
            max_revenue = data["revenue"]
            max_count = data["count"]
            peak_date = date

    return (peak_date, max_revenue, max_count)


# Ques 3 Task 2.3
def low_performing_products(transactions, threshold=10):
    """
    I am identifying products with low sales quantity.
    """
    product_data = {}

    for t in transactions:
        name = t["ProductName"]
        qty = t["Quantity"]
        revenue = t["Quantity"] * t["UnitPrice"]

        if name not in product_data:
            product_data[name] = {
                "quantity": 0,
                "revenue": 0
            }

        product_data[name]["quantity"] += qty
        product_data[name]["revenue"] += revenue

    result = []

    for name, data in product_data.items():
        if data["quantity"] < threshold:
            result.append((name, data["quantity"], data["revenue"]))

    # sort by quantity ascending
    result.sort(key=lambda x: x[1])

    return result

