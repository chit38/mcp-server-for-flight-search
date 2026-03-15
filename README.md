# MCP Server for Flight Search

This repository hosts a Python-based Micro-Controller Platform (MCP) server designed for flight search functionalities. It integrates with external flight APIs to provide various flight-related data.

## Features (Available APIs)

This MCP server exposes the following tools (APIs) for flight search operations:

*   **`airport_search`**: Used to search for airports based on a query.
*   **`get_flight_results`**: Retrieves flight results between a specified origin, destination, and date.
*   **`get_direct_destinations`**: Provides a list of direct flight destinations from a given origin airport within a specific country.
*   **`get_airline_destinations`**: Lists destinations served by a particular airline within a specified country.

These tools are defined in `mcp_tools/flight_tools.py` and are exposed via the `FastMCP` server.

## Setup and Installation

### Prerequisites

*   Python (version not specified, but Python 3.x is standard)

### Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd mcp-server-for-flight-search
    ```
2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv mcp_env
    source mcp_env/bin/activate # On Windows: `mcp_env\Scripts\activate`
    ```
3.  **Install dependencies:**
    The project requires `mcp`, `requests`, and `dotenv`.
    ```bash
    pip install mcp requests python-dotenv
    ```

### Environment Variables

Securely manage your API credentials by creating a `.env` file in the root directory.

1.  **Create `.env`:** Copy the content from `.env.example` into a new file named `.env`.
    ```
    API_KEY = API Key
    API_SECRET = API Secret
    ```
2.  **Populate `.env`:** Replace `API Key` and `API Secret` with your actual credentials.
    *Example `.env`:*
    ```
    API_KEY = your_actual_api_key
    API_SECRET = your_actual_api_secret
    ```
    The `.env` file is ignored by Git to protect your sensitive information.

## Running the Server

To start the MCP server, execute the `app.py` file:

```bash
python app.py
```
This will run the `FastMCP` server, making the defined tools available.

## Adding the MCP server to the Claude desktop. 
Add the following details in config file of claude desktop
```bash
"mcpServers": {
    "trip-helper": {
          "command": "python",
          "args": [<path to repo>/app.py],
        }
}
```
