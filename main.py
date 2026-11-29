# AI Acknowlegement:
# ChatGPT was used to explain python concepts,
# review my code.
import json
from datetime import datetime
import getpass
import hashlib
import secrets
import math 
print("BANSAB VENTURES")
print("==============================")
print("INVENTORY MANAGEMENT SYSTEM")
print("Manage smarter. Grow stronger.")

try:
    with open("phones.json", "r") as file:
        phones = json.load(file)

except FileNotFoundError:
    phones = []
except (json.JSONDecodeError, OSError):
    print("Unable to load phones.json. Please check the file.")
    raise SystemExit(1)
 
for phone in phones:
    phone.setdefault("status", "In stock")
with open("phones.json", "w") as file:
    json.dump(phones, file, indent=4)

running = True
try:
    with open("sales.json", "r") as file:
        sales = json.load(file)
except FileNotFoundError:
    sales = []
except (json.JSONDecodeError, OSError):
    print("Unable to load sales.json. Please check the file.")
    raise SystemExit(1)
try:
    with open("warranties.json", "r") as file:
        warranties = json.load(file)

except FileNotFoundError:
    warranties = []
except (json.JSONDecodeError, OSError):
    print("Unable to load warranties.json. Please check the file.")
    raise SystemExit(1)
# Returns storage
try:
    with open("returns.json", "r") as file:
        returns = json.load(file)

except FileNotFoundError:
    returns = []
except (json.JSONDecodeError, OSError):
    print("Unable to load returns.json. Please check the file.")
    raise SystemExit(1)
try:
    with open("users.json", "r") as file:
        users = json.load(file)
except FileNotFoundError:
    users = []
except (json.JSONDecodeError, OSError):
    print("Unable to load users.json. Please check the file.")
    raise SystemExit(1)
if len(users) == 0:
    print("BANSAB FIRST-TIME ADMIN SETUP")
    full_name = input("Enter your full name: ")
    username = input("Create your username: ")
    password = getpass.getpass("Create your password: ")
    confirm_password = getpass.getpass("Confirm your password: ")
    if password == confirm_password:
        print("Passwords match.")
        salt = secrets.token_hex(16)
        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            bytes.fromhex(salt),
            600000
        ).hex()
        user = {
            "full_name": full_name,
            "username": username,
            "password_hash": password_hash,
            "salt": salt,
            "role": "Admin"
        }
        users.append(user)
        with open("users.json", "w") as file:
            json.dump(users, file, indent=4)

        print("Admin account created successfully!")

    else:
        print("Passwords do not match.")
print("==============================")
print("BANSAB LOGIN")
print("==============================")
login_username = input("Enter your username: ")
login_password = getpass.getpass("Enter your password: ")
logged_in = False
for user in users:
    if user["username"] == login_username:
        print("Username found.")
        if user.get("status", "Active") == "Inactive":
            print("This account has been deactivated.")
            break
        login_hash = hashlib.pbkdf2_hmac(
            "sha256",
            login_password.encode(),
            bytes.fromhex(user["salt"]),
            600000
        ).hex()

        if secrets.compare_digest(login_hash, user["password_hash"]):
            logged_in = True
            current_role = user["role"]
            current_name = user["full_name"]
            current_username = user["username"]
            print("Login successful!")
            print("Welcome,", current_name)
            print("Role:", current_role)
        else:
            print("Incorrect password.")
if logged_in == False:
    print("Access denied. Invalid username or password.")
    running = False
while running:
    print("BANSAB INVENTORY MANAGEMENT SYSTEM")
    if current_role == "Admin":
        print("1. Add New phone")
    print("2. view Inventory")
    print("3. Search Phone by IMEI")
    print("4. Check Low Stock")
    print("5. Exit")
    print("6. Update Phone Stock Status")
    print("7. Complete Phone Sale")
    print("8. Review sales History")
    print("9. Daily Sales Report")
    print("10. Monthly Sales Report")
    if current_role == "Admin":
       print("11. Yearly Sales Report")
       print("12. Create Staff Account")
       print("13. Edit Phone Details")
       print("14. Archive Phone") 
       print("15. View Staff Accounts")
       print("16. Deactivate Staff Account")
    print("17. Register Warranty Claim")
    print("18. View Warranty Claims")
    if current_role == "Admin":
       print("19. Review Warranty Claim") 
    print("20. Register Return Request")
    print("21. View Return Requests")
    if current_role == "Admin":
        print("22. Review Return Request")
    choice = input("Enter your choice: ").strip()
    if choice in ["1", "11", "12", "13", "14", "15", "16", "19", "22"] and current_role != "Admin":
        print("Access denied. Admin permission required.")
        continue

    if choice == "1":
        phone_brand = input("Enter phone brand: ").strip()
        phone_model = input("Enter phone model: ").strip()
        phone_storage = input("Enter phone storage: ").strip()
        phone_colour = input("Enter phone colour: ").strip()
        phone_location = input("Enter phone location: ").strip()
        phone_imei = input("Enter phone imei: ").strip()
        if not all([phone_brand, phone_model, phone_storage, phone_colour, phone_location, phone_imei]):
            print("All phone information fields are required.")
            continue
        if len(phone_imei) != 15 or not phone_imei.isascii() or not phone_imei.isdigit():
            print("IMEI must contain exactly 15 digits.")
            continue
        imei_exists = False

        for phone in phones:
            if phone["imei"] == phone_imei:
                imei_exists = True
        if imei_exists == True:
                print("This IMEI already exists! phone cannot be added.")

        else:
                print("IMEI is available. Continue adding phone.")
                try:
                    selling_price = float(input("Enter selling price (₦): "))
                    purchase_cost = float(input("Enter purchase cost (₦): "))
                except ValueError:
                    print("Invalid price. Please enter a numerical value.")
                    continue
                if selling_price <= 0 or purchase_cost <= 0:
                    print("Selling price and purchase cost must be greater than zero.")
                    continue
                if not math.isfinite(selling_price) or not math.isfinite(purchase_cost):
                    print("Please enter a valid finite price.")
                    continue
                phone = {
                    "brand": phone_brand,
                    "model": phone_model,
                    "storage": phone_storage,
                    "colour": phone_colour,
                    "location": phone_location,
                    "imei": phone_imei,
                    "selling_price": selling_price,
                    "purchase_cost": purchase_cost,
                    "status": "In stock"
                }

                phones.append(phone)

                with open("phones.json", "w") as file:
                    json.dump(phones, file, indent=4)

                print("Phone added successfully!")

                print(phone)
    elif choice == "2":
        print("BANSAB PHONE INVENTORY")
        print("Total recorded phones:", len(phones))
        available_count = 0
        pending_count = 0
        sold_count = 0
        archived_count = 0
        returned_count = 0
        for phone in phones:
            if phone["status"] == "In stock":
                available_count = available_count + 1
            elif phone["status"] == "Pending":
                pending_count = pending_count + 1

            elif phone["status"] == "Sold":
                sold_count = sold_count + 1
            elif phone["status"] == "Archived":
                archived_count = archived_count + 1
            elif phone["status"] == "Returned":
                returned_count = returned_count + 1
        print("Available phones:", available_count)
        print("Pending phones:", pending_count)
        print("Sold phones:", sold_count)
        print("Archived phones:", archived_count)
        print("Returned phones:", returned_count)
        if len(phones) == 0:
            print("No phones have been added yet.")

        else:
            for phone in phones:
                print("------------------------------")
                print("Brand:", phone["brand"])
                print("Model:", phone["model"])
                print("Storage:", phone["storage"])
                print("Colour:", phone["colour"])
                print ("Location:", phone.get("location", "Not recorded"))
                print("Stock Status:", phone.get("status", "In stock"))
                print("IMEI:", phone["imei"])
                print("Selling Price: ₦", format(phone["selling_price"], ",.0f"))
                if current_role == "Admin" and phone["status"] == "Archived":
                    print("Archive Reason:", phone.get("archive_reason", "Not recorded"))
                    print("Archived By:", phone.get("archived_by", "Not recorded"))
                    print("Archive Date:", phone.get("archive_date", "Not recorded"))
                    print("Archive Time:", phone.get("archive_time", "Not recorded"))
                print("------------------------------")
    elif choice == "3":
         search_imei = input("Enter IMEI to search: ")
         found = False

         for phone in phones:
             if phone["imei"] == search_imei:
                 found = True
                 print("Phone found!")
                 print("Brand:", phone["brand"])
                 print("Model:", phone["model"])
                 print("Storage:", phone["storage"])
                 print("Colour:", phone["colour"])
                 print("IMEI:", phone["imei"])
                 print("Location:", phone.get("location", "Not recorded"))
                 print("Stock Status:", phone["status"])
                 print("Selling Price: ₦", format(phone["selling_price"], ",.0f"))

                 if current_role == "Admin":
                    print("Purchase Cost: ₦", format(phone["purchase_cost"], ",.0f"))

         if found == False:
            print("Phone not found.")

    elif choice == "4":
        print("BANSAB LOW STOCK ALERT")
        low_stock_threshold = 3

        model_brand = input("Enter phone brand: ")
        model_name = input("Enter phone model: ")
        model_count = 0
        for phone in phones:
            if phone["brand"] == model_brand and phone["model"] == model_name and phone["status"] == "In stock":               
                model_count = model_count + 1
        if model_count == 0:
            print("Out of stock")

        elif model_count <= low_stock_threshold:
            print("Low stock:", model_count, "phones remaining")

        else:
            print("In stock:", model_count, "phones available")
    elif choice == "5":
        running = False
        print("Thank you for using Bansab")
    elif choice == "6":
        update_imei = input("Enter phone IMEI: ")
        found = False
        for phone in phones:
            if phone["imei"] == update_imei:
                found = True
                print("Phone found!")
                print("Current status:", phone.get("status", "In stock"))
                if phone["status"] == "Sold":
                    print("This phone has already been sold.")
                elif phone["status"] == "Archived":
                    print("This phone has been archived.")
                elif phone["status"] == "Returned":
                    print("Returned phone status cannot be changed.")
                else:
                    print("Choose new phone status:")
                    print("1. In stock")
                    print("2. Pending")
                    new_status = input("Enter your choice: ")
                    if new_status == "1":
                        phone["status"] = "In stock"

                    elif new_status == "2":
                        phone["status"] = "Pending"
                    else:
                        print("Invalid status choice.")

        if found == False:
                print("Phone not found.")
        with open("phones.json", "w") as file:
            json.dump(phones, file, indent=4)
    elif choice == "7":
        sale_imei = input("Enter phone IMEI to sell: ")
        found = False
        for phone in phones:
            if phone["imei"] == sale_imei:
                found = True
                print("Phone found!")
                if phone["status"] == "Sold":
                    print("This phone has already been sold.")
                elif phone["status"] == "Archived":
                    print("This phone has been archived and cannot be sold.")
                elif phone["status"] == "Returned":
                    print("This phone has been returned and cannot be sold.")
                else:
                    print("Phone is available for sale.")
                    print("Brand:", phone["brand"])
                    print("Model:", phone["model"])
                    print("Storage:", phone["storage"])
                    print("Colour:", phone["colour"])
                    print("IMEI:", phone["imei"])
                    print("Selling Price: ₦", format(phone["selling_price"], ",.0f"))
                    confirm_sale = input("Confirm sale? (yes/no): ")
                    if confirm_sale.lower() == "yes":
                        
                        sale_date = datetime.now().strftime("%d/%m/%Y")
                        sale_time = datetime.now().strftime("%H:%M:%S")
                        profit = phone["selling_price"] - phone["purchase_cost"]
                        sale_year = datetime.now().year
                        transaction_id = "BSV-" + str(sale_year) + "-" + str(len(sales) + 1).zfill(4)
                        sale = {
                            "transaction_id": transaction_id,
                            "brand": phone["brand"],
                            "model": phone["model"],
                            "imei": phone["imei"],
                            "selling_price": phone["selling_price"],
                            "purchase_cost": phone["purchase_cost"],
                            "profit": profit,
                            "sale_date": sale_date,
                            "sale_time": sale_time,
                            "sold_by": current_username,
                            "staff_name": current_name
                        }
                        sales.append(sale)
                        with open("sales.json", "w") as file:
                            json.dump(sales, file, indent=4)
                        phone["status"] = "Sold"
                        with open("phones.json", "w") as file:
                            json.dump(phones, file, indent=4)
                            print("==============================")
                            print("BANSAB VENTURES")
                            print("SALE COMPLETED SUCCESSFULLY")
                            print("==============================")
                            print("Transaction ID:", transaction_id)
                            print("Product:", phone["brand"], phone["model"])
                            print("IMEI:", phone["imei"])
                            print("Amount Paid: ₦", format(phone["selling_price"], ",.0f"))
                            print("Date:", sale_date)
                            print("Time:", sale_time)
                            print("Stock Status:", phone["status"])
                            print("==============================")
                    elif confirm_sale.lower() == "no":
                        print("Sale cancelled.")

                    else:
                        print("Invalid response.")
        if found == False:
            print("Phone not found.")
        
    elif choice == "8": 
        print("BANSAB SALES HISTORY")
        sales_found = False
        if len(sales) == 0:
            print("No sales have been recorded yet.")
        else:
            for sale in sales:
                if current_role != "Admin" and sale.get("sold_by") != current_username:
                    continue
                sales_found = True
                print("==============================")
                print("Transaction ID:", sale["transaction_id"])
                print("Product:", sale["brand"], sale["model"])
                print("IMEI:", sale["imei"])
                print("Amount Paid: ₦", format(sale["selling_price"], ",.0f"))
                print("Date:", sale["sale_date"])
                print("Time:", sale["sale_time"])
                print("Sold By:", sale.get("staff_name", "Not recorded"))
                print("==============================")
            if sales_found == False:
                print("You have not completed any sales yet.")
    elif choice == "9": 
                print("BANSAB DAILY SALES REPORT")
                today = datetime.now().strftime("%d/%m/%Y")
                print("Date:", today)
                total_sold = 0
                total_revenue = 0
                total_cost = 0
                total_profit = 0
                total_refunds = 0
                total_returns = 0
                for sale in sales:
                    if sale["sale_date"] == today:
                        total_sold = total_sold + 1
                        total_revenue = total_revenue + sale["selling_price"]
                        total_cost = total_cost + sale["purchase_cost"]
                        total_profit = total_profit + sale["profit"]
                for record in returns:
                    if record["status"] == "Approved" and record.get("review_date") == today:
                        total_refunds = total_refunds + record["refund_amount"]
                        total_returns = total_returns + 1

                net_revenue = total_revenue - total_refunds
                adjusted_profit = total_profit - total_refunds
                print("==============================")
                print("Total Phones Sold:", total_sold)
                print("Gross Revenue: ₦", format(total_revenue, ",.0f"))
                print("Total Returns:", total_returns)
                print("Total Refunds: ₦", format(total_refunds, ",.0f"))
                print("Net Revenue: ₦", format(net_revenue, ",.0f"))
                if current_role == "Admin":
                    print("Total Purchase Cost: ₦", format(total_cost, ",.0f"))
                    print("Gross Profit: ₦", format(total_profit, ",.0f"))
                    print("Adjusted Profit: ₦", format(adjusted_profit, ",.0f"))
                print("==============================")

    elif choice == "10":
        print("BANSAB MONTHLY SALES REPORT")
        current_month = datetime.now().strftime("%m/%Y")
        print("Month:", current_month)
        total_sold = 0
        total_revenue = 0
        total_cost = 0
        total_profit = 0
        total_refunds = 0
        total_returns = 0
        for sale in sales:
            if sale["sale_date"].endswith(current_month):
                total_sold = total_sold + 1
                total_revenue = total_revenue + sale["selling_price"]
                total_cost = total_cost + sale["purchase_cost"]
                total_profit = total_profit + sale["profit"]
        for record in returns:
            if record["status"] == "Approved" and record.get("review_date", "").endswith(current_month):
                total_refunds = total_refunds + record["refund_amount"]
                total_returns = total_returns + 1

        net_revenue = total_revenue - total_refunds
        adjusted_profit = total_profit - total_refunds
        print("==============================")
        print("Total Phones Sold:", total_sold)
        print("Gross Revenue: ₦", format(total_revenue, ",.0f"))
        print("Total Returns:", total_returns)
        print("Total Refunds: ₦", format(total_refunds, ",.0f"))
        print("Net Revenue: ₦", format(net_revenue, ",.0f"))
        if current_role == "Admin":
            print("Total Purchase Cost: ₦", format(total_cost, ",.0f"))
            print("Gross Profit: ₦", format(total_profit, ",.0f"))
            print("Adjusted Profit: ₦", format(adjusted_profit, ",.0f"))
        print("==============================") 
    elif choice == "11":
        print("BANSAB YEARLY SALES REPORT")
        current_year = datetime.now().strftime("%Y")
        print("Year:", current_year)
        total_sold = 0
        total_revenue = 0
        total_cost = 0
        total_profit = 0
        total_refunds = 0
        total_returns = 0
        for sale in sales:
            if sale["sale_date"].endswith(current_year):
                total_sold = total_sold + 1
                total_revenue = total_revenue + sale["selling_price"]
                total_cost = total_cost + sale["purchase_cost"]
                total_profit = total_profit + sale["profit"]
        for record in returns:
            if record["status"] == "Approved" and record.get("review_date", "").endswith(current_year):
                total_refunds = total_refunds + record["refund_amount"]
                total_returns = total_returns + 1

        net_revenue = total_revenue - total_refunds
        adjusted_profit = total_profit - total_refunds
        print("==============================")
        print("Total Phones Sold:", total_sold)
        print("Gross Revenue: ₦", format(total_revenue, ",.0f"))
        print("Total Returns:", total_returns)
        print("Total Refunds: ₦", format(total_refunds, ",.0f"))
        print("Net Revenue: ₦", format(net_revenue, ",.0f"))
        print("Total Purchase Cost: ₦", format(total_cost, ",.0f"))
        print("Gross Profit: ₦", format(total_profit, ",.0f"))
        print("Adjusted Profit: ₦", format(adjusted_profit, ",.0f"))
        print("==============================")   
    elif choice == "12":
        print("BANSAB STAFF REGISTRATION")
        full_name = input("Enter staff full name: ")
        username = input("Create staff username: ")
        password = getpass.getpass("Create staff password: ")
        confirm_password = getpass.getpass("Confirm staff password: ")
        username_exists = False

        for user in users:
            if user["username"] == username:
                username_exists = True

        if username_exists == True:
            print("Username already exists. Choose another username.")
            continue   
        if password != confirm_password:
            print("Passwords do not match. Please try again.")
            continue

        print("Passwords match.")
        if full_name.strip() == "" or username.strip() == "":
            print("Name and username cannot be empty.")
            continue

        if len(password) < 8:
            print("Password must contain at least 8 characters.")
            continue  
        salt = secrets.token_hex(16)

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            bytes.fromhex(salt),
            600000
        ).hex()   
        staff = {
            "full_name": full_name,
            "username": username,
            "password_hash": password_hash,
            "salt": salt,
            "role": "Sales Attendant"
        }    
        users.append(staff)  
        with open("users.json", "w") as file:
            json.dump(users, file, indent=4)

        print("Staff account created successfully!")
        print("Staff Name:", full_name)
        print("Role: Sales Attendant") 
         
    elif choice == "13":
        print("BANSAB EDIT PHONE DETAILS")
        edit_imei = input("Enter phone IMEI: ")
        found = False

        for phone in phones:
            if phone["imei"] == edit_imei:
                found = True

                if phone["status"] != "In stock":
                    print("Only available phones can be edited.")
                else:
                    print("Phone found!")
                    print("Brand:", phone["brand"])
                    print("Model:", phone["model"])
                    print("Colour:", phone["colour"])
                    print("1. Edit Brand")
                    print("2. Edit Model")
                    print("3. Edit Storage")
                    print("4. Edit Colour")
                    print("5. Edit Location")
                    print("6. Edit Selling Price")
                    print("7. Edit Purchase Cost")
                    print("8. Cancel")

                    edit_choice = input("Enter your choice: ").strip()
                    if edit_choice == "1":
                        new_brand = input("Enter new brand: ").strip()
                        if not new_brand:
                            print("Brand cannot be empty.")
                            break
                        phone["brand"] = new_brand
                    elif edit_choice == "2":
                        new_model = input("Enter new model: ").strip()
                        if not new_model:
                            print("Model cannot be empty.")
                            break
                        phone["model"] = new_model

                    elif edit_choice == "3":
                        new_storage = input("Enter new storage: ").strip()
                        if not new_storage:
                            print("Storage cannot be empty.")
                            break
                        phone["storage"] = new_storage

                    elif edit_choice == "4":
                        new_colour = input("Enter new colour: ").strip()
                        if not new_colour:
                            print("Colour cannot be empty.")
                            break
                        phone["colour"] = new_colour

                    elif edit_choice == "5":
                        new_location = input("Enter new location: ").strip()
                        if not new_location:
                            print("Location cannot be empty.")
                            break
                        phone["location"] = new_location
                    elif edit_choice == "6":
                        try:
                            new_price = float(input("Enter new selling price: "))
                            if new_price <= 0 or not math.isfinite(new_price):
                                print("Price must be finite and greater than zero.")
                                break
                            phone["selling_price"] = new_price
                        except ValueError:
                            print("Please enter a valid price.")
                            break

                    elif edit_choice == "7":
                        try:
                            new_cost = float(input("Enter new purchase cost: "))
                            if new_cost <= 0 or not math.isfinite(new_cost):
                                print("Cost must be finite and greater than zero.")
                                break
                            phone["purchase_cost"] = new_cost
                        except ValueError:
                            print("Please enter a valid cost.")
                            break

                    elif edit_choice == "8":
                        print("Editing cancelled.")
                        break

                    else:
                        print("Invalid editing choice.")
                        break
                    with open("phones.json", "w") as file:
                        json.dump(phones, file, indent=4)

                    print("Phone details updated successfully!")
                    break

        if found == False:
            print("Phone not found.")   
    elif choice == "14":
        print("BANSAB ARCHIVE PHONE")
        archive_imei = input("Enter phone IMEI: ")
        found = False

        for phone in phones:
            if phone["imei"] == archive_imei:
                found = True

                if phone["status"] != "In stock":
                    print("Only available phones can be archived.")
                else:
                    print("Phone found!")
                    print("Brand:", phone["brand"])
                    print("Model:", phone["model"])
                    confirm_archive = input("Confirm archive? (yes/no): ")

                    if confirm_archive.lower() == "yes":
                        archive_reason = input("Enter reason for archiving: ")

                        if archive_reason.strip() == "":
                            print("Archive reason cannot be empty.")
                            break

                        phone["status"] = "Archived"
                        phone["archive_reason"] = archive_reason
                        phone["archived_by"] = current_name
                        phone["archive_date"] = datetime.now().strftime("%d/%m/%Y")
                        phone["archive_time"] = datetime.now().strftime("%H:%M:%S")
                        with open("phones.json", "w") as file:
                            json.dump(phones, file, indent=4)

                        print("Phone archived successfully!")

                    elif confirm_archive.lower() == "no":
                        print("Archiving cancelled.")

                    else:
                        print("Invalid response.")

        if found == False:
            print("Phone not found.")
    elif choice == "15":
        print("BANSAB STAFF ACCOUNTS")

        for user in users:
            print("------------------------------")
            print("Full Name:", user["full_name"])
            print("Username:", user["username"])
            print("Role:", user["role"])
            print("Account Status:", user.get("status", "Active"))
            print("------------------------------")
    elif choice == "16":
        print("BANSAB DEACTIVATE STAFF ACCOUNT")
        staff_username = input("Enter staff username: ")
        found = False

        for user in users:
            if user["username"] == staff_username:
                found = True

                if user["role"] == "Admin":
                    print("Admin accounts cannot be deactivated.")

                elif user.get("status", "Active") == "Inactive":
                    print("This account is already inactive.")

                else:
                    print("Staff found!")
                    print("Full Name:", user["full_name"])
                    print("Username:", user["username"])
                    confirm_deactivation = input("Deactivate account? (yes/no): ")

                    if confirm_deactivation.lower() == "yes":
                        user["status"] = "Inactive"

                        with open("users.json", "w") as file:
                            json.dump(users, file, indent=4)

                        print("Staff account deactivated successfully!")

                    elif confirm_deactivation.lower() == "no":
                        print("Deactivation cancelled.")

                    else:
                        print("Invalid response.")

        if found == False:
            print("Staff account not found.")
    elif choice == "17":
        print("BANSAB WARRANTY REGISTRATION")
        warranty_imei = input("Enter phone IMEI: ")
        duplicate_claim = False

        for warranty in warranties:
            if warranty["imei"] == warranty_imei and warranty["status"] == "Pending":
                duplicate_claim = True
                break

        if duplicate_claim == True:
            print("This phone already has a pending warranty claim.")
            continue
        found = False
        for sale in sales:
            if sale["imei"] == warranty_imei:
                found = True
                print("Sale record found!")
                print("Brand:", sale["brand"])
                print("Model:", sale["model"])
                print("Transaction ID:", sale["transaction_id"])
                print("Date Sold:", sale["sale_date"])
                customer_name = input("Enter customer name: ")
                complaint = input("Describe the phone fault: ")
                if customer_name.strip() == "" or complaint.strip() == "":
                    print("Customer name and complaint cannot be empty.")
                    break

                warranty_id = "WAR-" + str(len(warranties) + 1).zfill(4)
                warranty_date = datetime.now().strftime("%d/%m/%Y")
                warranty = {
                    "warranty_id": warranty_id,
                    "imei": warranty_imei,
                    "transaction_id": sale["transaction_id"],
                    "brand": sale["brand"],
                    "model": sale["model"],
                    "customer_name": customer_name,
                    "complaint": complaint,
                    "warranty_date": warranty_date,
                    "registered_by": current_name,
                    "status": "Pending"
                }
                warranties.append(warranty)

                with open("warranties.json", "w") as file:
                    json.dump(warranties, file, indent=4)

                print("Warranty claim registered successfully!")
                print("Warranty ID:", warranty_id)
                print("Warranty Status: Pending")
                break
        if found == False:
            print("No sale record found for this IMEI.")
    elif choice == "18":
        print("BANSAB WARRANTY RECORDS")

        if len(warranties) == 0:
            print("No warranty claims recorded.")
        else:
            for warranty in warranties:
                print("==============================")
                print("Warranty ID:", warranty["warranty_id"])
                print("Product:", warranty["brand"], warranty["model"])
                print("IMEI:", warranty["imei"])
                print("Customer:", warranty["customer_name"])
                print("Complaint:", warranty["complaint"])
                print("Date Reported:", warranty["warranty_date"])
                print("Registered By:", warranty["registered_by"])
                print("Status:", warranty["status"])
                if warranty["status"] != "Pending":
                    print("Reviewed By:", warranty.get("reviewed_by", "Not recorded"))
                    print("Review Date:", warranty.get("review_date", "Not recorded"))
                print("==============================")
    elif choice == "19":
        print("BANSAB WARRANTY REVIEW")
        review_id = input("Enter warranty ID: ")
        found = False

        for warranty in warranties:
            if warranty["warranty_id"] == review_id:
                found = True

                if warranty["status"] != "Pending":
                    print("This claim has already been reviewed.")
                else:
                    print("Warranty claim found!")
                    print("Customer:", warranty["customer_name"])
                    print("Product:", warranty["brand"], warranty["model"])
                    print("Complaint:", warranty["complaint"])
                    print("1. Approve Claim")
                    print("2. Reject Claim")
                    print("3. Cancel")
                    review_choice = input("Enter your choice: ")

                    if review_choice == "1":
                        warranty["status"] = "Approved"

                    elif review_choice == "2":
                        warranty["status"] = "Rejected"

                    elif review_choice == "3":
                        print("Review cancelled.")
                        break

                    else:
                        print("Invalid choice.")
                        break
                    warranty["reviewed_by"] = current_name
                    warranty["review_date"] = datetime.now().strftime("%d/%m/%Y")

                    with open("warranties.json", "w") as file:
                        json.dump(warranties, file, indent=4)

                    print("Warranty claim updated successfully!")
                    print("New Status:", warranty["status"])
                    break
        if found == False:
            print("Warranty claim not found.")
    elif choice == "20":
        print("BANSAB RETURN REGISTRATION")
        return_imei = input("Enter phone IMEI: ").strip()
        duplicate_return = False

        for record in returns:
            if record["imei"] == return_imei and record["status"] in ["Pending", "Approved"]:
                duplicate_return = True
                break

        if duplicate_return == True:
            print("This phone already has a pending or approved return.")
            continue
        found = False

        for sale in sales:
            if sale["imei"] == return_imei:
                found = True
                print("Sale record found!")
                print("Transaction ID:", sale["transaction_id"])
                print("Brand:", sale["brand"])
                print("Model:", sale["model"])
                print("Date Sold:", sale["sale_date"])
                print("Amount Paid: ₦", format(sale["selling_price"], ",.0f"))
                customer_name = input("Enter customer name: ")
                return_reason = input("Enter reason for return: ")

                if customer_name.strip() == "" or return_reason.strip() == "":
                    print("Customer name and return reason cannot be empty.")
                    break

                return_id = "RET-" + str(len(returns) + 1).zfill(4)
                return_date = datetime.now().strftime("%d/%m/%Y")
                return_record = {
                    "return_id": return_id,
                    "imei": return_imei,
                    "transaction_id": sale["transaction_id"],
                    "brand": sale["brand"],
                    "model": sale["model"],
                    "customer_name": customer_name,
                    "return_reason": return_reason,
                    "amount_paid": sale["selling_price"],
                    "return_date": return_date,
                    "registered_by": current_name,
                    "status": "Pending",
                    "refund_amount": 0
                }
                returns.append(return_record)

                with open("returns.json", "w") as file:
                    json.dump(returns, file, indent=4)

                print("Return request registered successfully!")
                print("Return ID:", return_id)
                print("Return Status: Pending")
                break
                

        if found == False:
            print("No sale record found for this IMEI.")
    elif choice == "21":
        print("BANSAB RETURN RECORDS")

        if len(returns) == 0:
            print("No return requests recorded.")
        else:
            for record in returns:
                print("==============================")
                print("Return ID:", record["return_id"])
                print("Product:", record["brand"], record["model"])
                print("IMEI:", record["imei"])
                print("Customer:", record["customer_name"])
                print("Reason:", record["return_reason"])
                print("Date Reported:", record["return_date"])
                print("Registered By:", record["registered_by"])
                print("Amount Paid: ₦", format(record["amount_paid"], ",.0f"))
                print("Refund Amount: ₦", format(record["refund_amount"], ",.0f"))
                print("Status:", record["status"])
                print("==============================") 
    elif choice == "22":
        print("BANSAB RETURN REVIEW")
        review_id = input("Enter return ID: ").strip()
        found = False

        for record in returns:
            if record["return_id"] == review_id:
                found = True

                if record["status"] != "Pending":
                    print("This return has already been reviewed.")
                else:
                    print("Return request found!")
                    print("Customer:", record["customer_name"])
                    print("Product:", record["brand"], record["model"])
                    print("Reason:", record["return_reason"])
                    print("Amount Paid: ₦", format(record["amount_paid"], ",.0f"))
                    print("1. Approve Return")
                    print("2. Reject Return")
                    print("3. Cancel")
                    review_choice = input("Enter your choice: ").strip()

                    if review_choice == "1":
                        returned_phone = None
                        for phone in phones:
                            if phone["imei"] == record["imei"] and phone["status"] == "Sold":
                                returned_phone = phone
                                break
                        if returned_phone is None:
                            print("Matching sold phone not found.")
                            break

                        record["status"] = "Approved"
                        record["refund_amount"] = record["amount_paid"]
                        returned_phone["status"] = "Returned"
                        with open("phones.json", "w") as file:
                            json.dump(phones, file, indent=4)

                    elif review_choice == "2":
                        record["status"] = "Rejected"
                        record["refund_amount"] = 0

                    elif review_choice == "3":
                        print("Review cancelled.")
                        break

                    else:
                        print("Invalid choice.")
                        break
                    record["reviewed_by"] = current_name
                    record["review_date"] = datetime.now().strftime("%d/%m/%Y")

                    with open("returns.json", "w") as file:
                        json.dump(returns, file, indent=4)

                    print("Return request updated successfully!")
                    print("New Status:", record["status"])
                    print("Refund Amount: ₦", format(record["refund_amount"], ",.0f"))
                    break

        if found == False:
            print("Return request not found.")  
    else:
        print("Invalid choice. Please try again.")
        
        


    