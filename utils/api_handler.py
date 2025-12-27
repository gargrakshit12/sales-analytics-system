def fetch_product_info(product_id):
    api_data = {
        "P101": "Laptop",
        "P102": "Mouse",
        "P103": "Keyboard",
        "P104": "Monitor",
        "P105": "Webcam",
        "P106": "Headphones",
        "P107": "USB Cable",
        "P108": "External Hard Drive",
        "P109": "Wireless Mouse",
        "P110": "Laptop Charger"
    }
    return api_data.get(product_id, "Unknown")

#Ques 4 Task 3.1(a)
import requests

def fetch_all_products():
    """
    I am fetching all products from DummyJSON API.
    """
    url = "https://dummyjson.com/products?limit=100"

    try:
        response = requests.get(url)
        data = response.json()
        print("API fetch successful")
        return data.get("products", [])

    except Exception as e:
        print("API fetch failed")
        return []


#Ques 4 Task 3.1(b)
def create_product_mapping(api_products):
    """
    I am creating a mapping of product ID to product details.
    """
    product_mapping = {}

    for product in api_products:
        product_mapping[product["id"]] = {
            "title": product.get("title"),
            "category": product.get("category"),
            "brand": product.get("brand"),
            "rating": product.get("rating")
        }

    return product_mapping


#Ques 4 Task 3.2
def enrich_sales_data(transactions, product_mapping):
    """
    Enriches sales transactions using API data
    """
    enriched = []

    for t in transactions:
        new_t = t.copy()

        try:
            numeric_id = int(t["ProductID"][1:])  # P101 -> 101
        except:
            numeric_id = None

        if numeric_id in product_mapping:
            api_info = product_mapping[numeric_id]
            new_t["API_Category"] = api_info["category"]
            new_t["API_Brand"] = api_info["brand"]
            new_t["API_Rating"] = api_info["rating"]
            new_t["API_Match"] = True
        else:
            new_t["API_Category"] = None
            new_t["API_Brand"] = None
            new_t["API_Rating"] = None
            new_t["API_Match"] = False

        enriched.append(new_t)

    return enriched


#Ques 4 Helper Function
def save_enriched_data(enriched_transactions, filename="data/enriched_sales_data.txt"):
    """
    Saves enriched sales data into a text file
    """
    with open(filename, "w") as file:
        file.write(
            "TransactionID|Date|ProductID|ProductName|Quantity|UnitPrice|CustomerID|Region|"
            "API_Category|API_Brand|API_Rating|API_Match\n"
        )

        for t in enriched_transactions:
            file.write(
                f"{t['TransactionID']}|{t['Date']}|{t['ProductID']}|{t['ProductName']}|"
                f"{t['Quantity']}|{t['UnitPrice']}|{t['CustomerID']}|{t['Region']}|"
                f"{t.get('API_Category')}|{t.get('API_Brand')}|"
                f"{t.get('API_Rating')}|{t.get('API_Match')}\n"
            )

