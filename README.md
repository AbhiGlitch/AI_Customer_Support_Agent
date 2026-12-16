# AI Customer Support Agent

An AI-powered customer support application built using **Google Gemini, LangChain, LangGraph, FastAPI, and Streamlit**.

The application uses an AI agent with tool calling to handle common customer support requests, including order tracking, refund eligibility checks, and support ticket creation.

## Live Demo

- **Frontend:** https://ai-customer-support-frontend-6hqi.onrender.com
- **Backend API:** https://ai-customer-support-backend-3j21.onrender.com
- **API Documentation:** https://ai-customer-support-backend-3j21.onrender.com/docs

*Note: The first request may take some time because the free hosting service can spin down when inactive.*

## Project Overview

The AI Customer Support Agent understands customer messages and automatically selects the appropriate tool to complete support tasks.

It uses Google Gemini for intelligent tool selection and LangGraph to control the agent workflow and maintain conversation context.

## Features

- **Order Tracking:** Check the delivery status of customer orders.
- **Refund Eligibility:** Check whether an order qualifies for a refund.
- **Support Ticket Creation:** Create support tickets for customer issues.
- **AI Tool Calling:** Gemini selects the appropriate tool based on the customer's request.
- **Conversation Memory:** Maintains conversation context using LangGraph checkpointing.
- **Unique Conversation IDs:** Keeps separate conversation histories for different chat sessions.
- **FastAPI Backend:** Handles requests and executes the AI agent.
- **Streamlit Frontend:** Provides a simple conversational interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini | LLM and tool selection |
| LangChain | LLM integration and tool definition |
| LangGraph | Agent workflow and conversation memory |
| FastAPI | Backend API |
| Streamlit | Frontend chat interface |
| Requests | Frontend-backend communication |
| Git and GitHub | Version control |
| Render | Application deployment |

## Project Architecture

```text
             Customer
                 |
                 v
          Streamlit Frontend
                 |
                 v
             FastAPI
                 |
                 v
          LangGraph Workflow
                 |
                 v
           Gemini LLM
                 |
          Tool Selection
                 |
       +---------+---------+
       |         |         |
       v         v         v
    Order     Refund    Support
    Status   Eligibility  Ticket
       |         |         |
       +---------+---------+
                 |
                 v
           Tool Results
                 |
                 v
          Gemini Response
                 |
                 v
          Streamlit UI
```

## Agent Workflow

1. Customer enters a message through Streamlit.
2. Streamlit sends the message to the FastAPI backend.
3. FastAPI passes the message to the LangGraph workflow.
4. Gemini identifies whether a tool is required.
5. LangGraph executes the selected tool.
6. The tool result is returned to the AI agent.
7. Gemini generates a response for the customer.
8. LangGraph maintains conversation context using checkpointing.

## Available Tools

| Tool | Description |
|---|---|
| Order Status | Checks order delivery status |
| Refund Eligibility | Checks refund eligibility |
| Support Ticket | Creates customer support tickets |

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

Open another terminal:

```bash
streamlit run app.py
```

## Example Queries

```text
Check the delivery status of order 101.

Check refund eligibility for order 102.

Create a support ticket for customer C101 regarding a delayed order.

My name is Abhi. Remember my name.

What is my name?
```

## Testing

The project includes test files for:

- Tool functionality
- Gemini connection
- Agent tool selection
- LangGraph workflow execution
- Conversation memory

The main features have also been tested through the deployed application.

## Sample Data and Limitations

- Uses sample order records for demonstration.
- Refund eligibility follows a simplified sample business rule.
- Support tickets are stored in memory and are not permanently saved.
- Conversation memory uses `InMemorySaver`, so checkpoints are lost when the backend restarts.
- This project is a portfolio prototype, not a production customer support system.

## Author

**Abhi**

GitHub: https://github.com/AbhiGlitch

Project Repository: https://github.com/AbhiGlitch/AI_Customer_Support_Agent