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
