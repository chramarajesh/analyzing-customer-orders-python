# Customer Orders

orders = [
    ("Alice", "Laptop", 800, "Electronics"),
    ("Alice", "Headphones", 100, "Electronics"),
    ("Bob", "T-Shirt", 30, "Clothing"),
    ("Bob", "Jeans", 50, "Clothing"),
    ("Charlie", "Mixer", 120, "Home Essentials"),
    ("Charlie", "Laptop", 800, "Electronics"),
    ("David", "Shoes", 70, "Clothing"),
    ("David", "Vacuum Cleaner", 150, "Home Essentials"),
    ("Emma", "Smartphone", 600, "Electronics"),
    ("Emma", "Curtains", 80, "Home Essentials")
]

# Customer → Products
customer_products = {}

for customer, product, price, category in orders:
    customer_products.setdefault(customer, []).append(product)

# Product → Category
product_category = {}

for customer, product, price, category in orders:
    product_category[product] = category

unique_categories = set(product_category.values())

# Customer spending
customer_total = {}

for customer, product, price, category in orders:
    customer_total[customer] = customer_total.get(customer, 0) + price

# Classification
customer_classification = {}

for customer, total in customer_total.items():

    if total > 100:
        customer_classification[customer] = "High Value Buyer."

    elif total >= 50:
        customer_classification[customer] = "Moderate Buyer"

    else:
        customer_classification[customer] = "Low Value Buyer"

# Revenue by category
category_revenue = {}

for customer, product, price, category in orders:
    category_revenue[category] = category_revenue.get(category, 0) + price

# Unique products
unique_products = {product for _, product, _, _ in orders}

# Electronics customers
electronics_customers = [
    customer
    for customer, product, price, category in orders
    if category == "Electronics"
]

# Top 3 customers
top_customers = sorted(
    customer_total.items(),
    key=lambda x: x[1],
    reverse=True
)[:3]

# Multiple category customers
customer_categories = {}

for customer, product, price, category in orders:
    customer_categories.setdefault(customer, set()).add(category)

multi_category_customers = [
    customer
    for customer, categories in customer_categories.items()
    if len(categories) > 1
]

# Common customers
electronics_set = {
    customer
    for customer, product, price, category in orders
    if category == "Electronics"
}

clothing_set = {
    customer
    for customer, product, price, category in orders
    if category == "Clothing"
}

common_customers = electronics_set.intersection(clothing_set)

# Output
print("Customer Spending")
for customer in customer_total:
    print(customer, customer_total[customer], customer_classification[customer])

print("\nRevenue by Category")
print(category_revenue)

print("\nTop 3 Customers")
print(top_customers)

print("\nCustomers purchasing multiple categories")
print(multi_category_customers)

print("\nCommon Electronics and Clothing customers")
print(common_customers)