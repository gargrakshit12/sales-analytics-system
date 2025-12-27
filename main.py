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
