orders = {
    "101": {
        "status": "Shipped",
        "amount": 2500
    },
    "102": {
        "status": "Delivered",
        "amount": 1500
    },
    "103": {
        "status": "Processing",
        "amount": 3000
    }
}


def check_order_status(order_id):

    if order_id not in orders:
        return "Order not found."

    return orders[order_id]["status"]


def check_refund_eligibility(order_id):

    if order_id not in orders:
        return "Order not found."

    if orders[order_id]["status"] == "Delivered":
        return "Refund eligible."

    return "Refund not eligible."


tickets = []


def create_support_ticket(customer_id, issue):

    ticket = {
        "customer_id": customer_id,
        "issue": issue,
        "status": "Open"
    }

    tickets.append(ticket)

    return "Support ticket created successfully."