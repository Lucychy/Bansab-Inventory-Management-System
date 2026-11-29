import json
import hashlib
import secrets
def load_json(filename):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, OSError):
        print("Unable to load", filename, "Please check the file.")
        raise SystemExit(1)
    
def save_json(filename, data):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)
def authenticate_user(users, username, password):
    for user in users:
        if user["username"] == username:
            if user.get("status", "Active") == "Inactive":
                return None
            login_hash = hashlib.pbkdf2_hmac(
                "sha256",
                password.encode(),
                bytes.fromhex(user["salt"]),
                600000
            ).hex()
            if secrets.compare_digest(login_hash, user["password_hash"]):
                return user

    return None
def find_phone(phones, imei):
    for phone in phones:
        if phone["imei"] == imei:
            return phone
    return None
def count_available_phones(phones, brand, model):
    model_count = 0
    for phone in phones:
        if phone["brand"] == brand and phone["model"] == model and phone["status"] == "In stock":
            model_count = model_count + 1
    return model_count
def calculate_sales_report(sales, returns, period):
    total_sold = 0
    total_revenue = 0
    total_cost = 0
    total_profit = 0
    total_refunds = 0
    total_returns = 0

    for sale in sales:
        if sale["sale_date"].endswith(period):
            total_sold = total_sold + 1
            total_revenue = total_revenue + sale["selling_price"]
            total_cost = total_cost + sale["purchase_cost"]
            total_profit = total_profit + sale["profit"]
    for record in returns:
        if record["status"] == "Approved" and record.get("review_date", "").endswith(period):
            total_refunds = total_refunds + record["refund_amount"]
            total_returns = total_returns + 1

    net_revenue = total_revenue - total_refunds
    adjusted_profit = total_profit - total_refunds
    return {
        "total_sold": total_sold,
        "total_revenue": total_revenue,
        "total_cost": total_cost,
        "total_profit": total_profit,
        "total_refunds": total_refunds,
        "total_returns": total_returns,
        "net_revenue": net_revenue,
        "adjusted_profit": adjusted_profit
    }