# AI Customer Support Agent

An AI-powered customer support application built using Google Gemini, LangChain, LangGraph, FastAPI, and Streamlit.

## Project Overview

The AI Customer Support Agent helps customers with common support requests using AI and automated tools.

Users can ask questions about their orders, check refund eligibility, and create support tickets through a conversational interface.

The application uses Gemini for intelligent tool selection and LangGraph to manage the agent workflow and conversation memory.

## Features

- **Order Tracking:** Check the delivery status of an order.
- **Refund Eligibility:** Check whether an order is eligible for a refund.
- **Support Ticket Creation:** Create support tickets for customer issues.
- **AI Tool Calling:** Gemini selects the appropriate tool based on the user's request.
- **Conversation Memory:** Maintains conversation context using LangGraph.
- **FastAPI Backend:** Processes customer messages and returns AI responses.
- **Streamlit Frontend:** Provides a simple chat interface.

## Technologies Used

- Python
- Google Gemini
- LangChain
- LangGraph
- FastAPI
- Streamlit
- Requests
- Git and GitHub

## Project Architecture

1. Customer enters a message through Streamlit.
2. Streamlit sends the message to the FastAPI backend.
3. FastAPI passes the message to the LangGraph agent.
4. Gemini identifies the appropriate tool.
5. LangGraph executes the selected tool.
6. The agent returns the result to the customer through Streamlit.

## Available Tools

| Tool | Description |
|---|---|
| Order Status | Checks order delivery status |
| Refund Eligibility | Checks refund eligibility |
| Support Ticket | Creates a customer support ticket |

## Project Structure

```text
AI_Customer_Support_Agent/
│
├── backend/
│   └── main.py
│
├── app.py
├── agent.py
├── tools.py
├── execute_tools.py
├── graph.py
├── llm.py
│
├── test_tools.py
├── test_llm.py
├── test_agent.py
├── test_graph.py
├── test_memory.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AbhiGlitch/AI_Customer_Support_Agent.git
```

### 2. Open the project folder

```bash
cd AI_Customer_Support_Agent
```

### 3. Create a virtual environment

```bash
python -m venv myvenv
```

### 4. Activate the environment

Windows:

```bash
myvenv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API Key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

### 7. Start FastAPI

```bash
uvicorn backend.main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

### 8. Start Streamlit

Open another terminal and run:

```bash
streamlit run app.py
```

## Example Queries

- Check the delivery status of order 101.
- Check refund eligibility for order 102.
- Create a support ticket for customer C101 because my order is delayed.

## Testing

The project includes individual Python test files for:

- Tool functionality
- Gemini connection
- Agent tool selection
- LangGraph execution
- Conversation memory

## Sample Data and Limitations

This project currently uses sample order data and in-memory support tickets. Refund eligibility follows a sample business rule. It is a portfolio prototype, not a production customer support system.

## Author

Abhi

GitHub: https://github.com/AbhiGlitch
