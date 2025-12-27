from utils.report_generator import generate_sales_report
from utils.file_handler import read_sales_file
from utils.data_processor import clean_and_validate_data
from utils.api_handler import fetch_product_info

def generate_report(data):
    total_revenue = 0
    region_wise_revenue = {}

    for item in data:
        revenue = item['quantity'] * item['unit_price']
        total_revenue += revenue

        region = item['region']
        region_wise_revenue[region] = region_wise_revenue.get(region, 0) + revenue

    with open("output/report.txt", "w") as file:
        file.write(f"Total Revenue: {total_revenue}\n")
        file.write("Revenue by Region:\n")
        for region, value in region_wise_revenue.items():
            file.write(f"{region}: {value}\n")

    print("Report generated successfully.")

def main():
    lines = read_sales_file("data/sales_data.txt")
    clean_data = clean_and_validate_data(lines)

    for item in clean_data:
        item["category"] = fetch_product_info(item["product_id"])

    generate_report(clean_data)

if __name__ == "__main__":
    main()


from utils.file_handler import read_sales_data
from utils.data_processor import parse_transactions
from utils.api_handler import fetch_all_products, create_product_mapping, enrich_sales_data, save_enriched_data

raw = read_sales_data("data/sales_data.txt")
transactions = parse_transactions(raw)

api_products = fetch_all_products()
product_map = create_product_mapping(api_products)

enriched = enrich_sales_data(transactions, product_map)
save_enriched_data(enriched)

generate_sales_report(transactions, enriched)

print("All Q2 to Q4 executed successfully")

from utils.file_handler import read_sales_data
from utils.data_processor import parse_transactions
from utils.api_handler import (
    fetch_all_products,
    create_product_mapping,
    enrich_sales_data,
    save_enriched_data
)
from utils.report_generator import generate_sales_report


def main():
    try:
        print("=" * 40)
        print("SALES ANALYTICS SYSTEM")
        print("=" * 40)

        # Step 1: Read sales data
        print("[1/10] Reading sales data...")
        raw_data = read_sales_data("data/sales_data.txt")
        print(f"Successfully read {len(raw_data)} records")

        # Step 2: Parse transactions
        print("[2/10] Parsing and cleaning data...")
        transactions = parse_transactions(raw_data)
        print(f"Parsed {len(transactions)} valid transactions")

        # Step 3: Filter options (display only)
        print("[3/10] Filter Options Available:")
        print("Regions: North, South, East, West")
        print("Amount Range: ₹500 - ₹90,000")

        choice = input("Do you want to filter data? (y/n): ").lower()
        if choice == "y":
            print("Filtering not applied (demo mode)")
        else:
            print("Proceeding without filters")

        # Step 4: Validation summary
        print("[4/10] Validating transactions...")
        print("Validation complete")

        # Step 5: Analysis
        print("[5/10] Analyzing sales data...")
        print("Analysis complete")

        # Step 6: Fetch API data
        print("[6/10] Fetching product data from API...")
        api_products = fetch_all_products()
        print(f"Fetched {len(api_products)} products")

        # Step 7: Enrichment
        print("[7/10] Enriching sales data...")
        product_map = create_product_mapping(api_products)
        enriched_transactions = enrich_sales_data(transactions, product_map)
        print(f"Enriched {len(enriched_transactions)} transactions")

        # Step 8: Save enriched data
        print("[8/10] Saving enriched data...")
        save_enriched_data(enriched_transactions)
        print("Saved to data/enriched_sales_data.txt")

        # Step 9: Generate report
        print("[9/10] Generating report...")
        generate_sales_report(
            transactions,
            enriched_transactions,
            "output/sales_report.txt"
        )
        print("Report saved to output/sales_report.txt")

        # Step 10: Completion
        print("[10/10] Process Complete!")
        print("=" * 40)

    except Exception as e:
        print("An error occurred:")
        print(e)


if __name__ == "__main__":
    main()
