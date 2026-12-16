from tools import check_order_status, check_refund_eligibility, create_support_ticket

status = check_order_status("101")

print(status)

check_refund = check_refund_eligibility("102")

print(check_refund)

ticket_response = create_support_ticket("C001", "Issue with order delivery.")

print(ticket_response)