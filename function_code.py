import functions_framework

# Hardcoded product inventory
PRODUCTS = {
    "SKU1001": {
        "name": "Wireless Mouse",
        "available": True
    },
    "SKU1002": {
        "name": "Mechanical Keyboard",
        "available": False
    },
    "SKU1003": {
        "name": "USB-C Dock",
        "available": True
    }
}


@functions_framework.http
def hello_http(request):
    """
    HTTP Cloud Run function.
    Example:
    https://SERVICE_URL?sku=SKU1001
    """

    sku = request.args.get("sku")

    if not sku:
        return {
            "message": "Provide a SKU using the sku query parameter.",
            "example": "?sku=SKU1001",
            "available_skus": list(PRODUCTS.keys())
        }, 200

    product = PRODUCTS.get(sku)

    if not product:
        return {
            "sku": sku,
            "status": "NOT_FOUND"
        }, 404

    return {
        "sku": sku,
        "product_name": product["name"],
        "available": product["available"]
    }, 200
