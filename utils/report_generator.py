from datetime import datetime
from collections import defaultdict


def generate_sales_report(transactions, enriched_transactions, output_file="output/sales_report.txt"):
    with open(output_file, "w") as f:

        # ================= HEADER =================
        f.write("SALES ANALYTICS REPORT\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Records Processed: {len(transactions)}\n")
        f.write("=" * 50 + "\n\n")

        # ================= OVERALL SUMMARY =================
        total_revenue = sum(t["Quantity"] * t["UnitPrice"] for t in transactions)
        total_transactions = len(transactions)
        avg_order_value = total_revenue / total_transactions if total_transactions else 0

        dates = [t["Date"] for t in transactions]

        f.write("OVERALL SUMMARY\n")
        f.write(f"Total Revenue: ₹{total_revenue:,.2f}\n")
        f.write(f"Total Transactions: {total_transactions}\n")
        f.write(f"Average Order Value: ₹{avg_order_value:,.2f}\n")
        f.write(f"Date Range: {min(dates)} to {max(dates)}\n")
        f.write("\n")

        # ================= REGION-WISE PERFORMANCE =================
        region_data = defaultdict(lambda: {"revenue": 0, "count": 0})

        for t in transactions:
            if not t["Region"].strip():
                continue
            amt = t["Quantity"] * t["UnitPrice"]
            region_data[t["Region"]]["revenue"] += amt
            region_data[t["Region"]]["count"] += 1

        f.write("REGION-WISE PERFORMANCE\n")
        f.write("Region | Sales | % of Total | Transactions\n")

        for region, data in sorted(region_data.items(), key=lambda x: x[1]["revenue"], reverse=True):
            percent = (data["revenue"] / total_revenue) * 100
            f.write(f"{region} | ₹{data['revenue']:,.2f} | {percent:.2f}% | {data['count']}\n")

        f.write("\n")

        # ================= TOP 5 PRODUCTS =================
        product_data = defaultdict(lambda: {"qty": 0, "revenue": 0})

        for t in transactions:
            product_data[t["ProductName"]]["qty"] += t["Quantity"]
            product_data[t["ProductName"]]["revenue"] += t["Quantity"] * t["UnitPrice"]

        f.write("TOP 5 PRODUCTS\n")
        f.write("Rank | Product | Quantity Sold | Revenue\n")

        for i, (prod, data) in enumerate(sorted(product_data.items(),
                                                 key=lambda x: x[1]["qty"],
                                                 reverse=True)[:5], start=1):
            f.write(f"{i} | {prod} | {data['qty']} | ₹{data['revenue']:,.2f}\n")

        f.write("\n")

        # ================= TOP 5 CUSTOMERS =================
        customer_data = defaultdict(lambda: {"spent": 0, "count": 0})

        for t in transactions:
            amt = t["Quantity"] * t["UnitPrice"]
            customer_data[t["CustomerID"]]["spent"] += amt
            customer_data[t["CustomerID"]]["count"] += 1

        f.write("TOP 5 CUSTOMERS\n")
        f.write("Rank | CustomerID | Total Spent | Orders\n")

        for i, (cid, data) in enumerate(sorted(customer_data.items(),
                                               key=lambda x: x[1]["spent"],
                                               reverse=True)[:5], start=1):
            f.write(f"{i} | {cid} | ₹{data['spent']:,.2f} | {data['count']}\n")

        f.write("\n")

        # ================= DAILY SALES TREND =================
        daily_data = defaultdict(lambda: {"revenue": 0, "count": 0, "customers": set()})

        for t in transactions:
            date = t["Date"]
            amt = t["Quantity"] * t["UnitPrice"]
            daily_data[date]["revenue"] += amt
            daily_data[date]["count"] += 1
            daily_data[date]["customers"].add(t["CustomerID"])

        f.write("DAILY SALES TREND\n")
        f.write("Date | Revenue | Transactions | Unique Customers\n")

        for date in sorted(daily_data):
            d = daily_data[date]
            f.write(f"{date} | ₹{d['revenue']:,.2f} | {d['count']} | {len(d['customers'])}\n")

        f.write("\n")

        # ================= PRODUCT PERFORMANCE =================
        best_day = max(daily_data.items(), key=lambda x: x[1]["revenue"])[0]

        f.write("PRODUCT PERFORMANCE ANALYSIS\n")
        f.write(f"Best Selling Day: {best_day}\n")

        # ================= API ENRICHMENT SUMMARY =================
        enriched_count = sum(1 for t in enriched_transactions if t.get("API_Match"))
        total_enriched = len(enriched_transactions)
        success_rate = (enriched_count / total_enriched) * 100 if total_enriched else 0

        failed_products = {t["ProductID"] for t in enriched_transactions if not t.get("API_Match")}

        f.write("API ENRICHMENT SUMMARY\n")
        f.write(f"Total Transactions Enriched: {enriched_count}\n")
        f.write(f"Success Rate: {success_rate:.2f}%\n")
        f.write("Products Not Enriched: " + ", ".join(failed_products) + "\n")

    print("Sales report generated successfully.")
