from langchain_core.tools import tool
from llm import llm
from tools import (
    check_order_status,
    check_refund_eligibility,
    create_support_ticket
)

@tool
def order_status_tool(order_id: str):
    """
    Check the status of an order by its ID.
    """
    return check_order_status(order_id)

@tool
def refund_eligibility_tool(order_id: str):
    """
    Check the refund eligibility of an order by its ID.
    """
    return check_refund_eligibility(order_id)

@tool
def support_ticket_tool(customer_name: str, issue_description: str):
    """
    Create a support ticket for a customer.
    """
    return create_support_ticket(customer_name, issue_description)


tools = [order_status_tool, refund_eligibility_tool, support_ticket_tool]

llm_with_tools = llm.bind_tools(tools)