from mcp.server.fastmcp import FastMCP
import platform
import datetime
import os

mcp = FastMCP("MyLocalTools")

@mcp.tool()
def get_system_status() -> str:
    """Returns the current local time and OS information."""
    return f"Time: {datetime.datetime.now()} | OS: {platform.system()} {platform.release()}"

@mcp.tool()
def calculate_loan(principal: float, rate: float, years: int) -> str:
    """Calculates monthly payment for a loan (Principal, Annual Rate %, Years)."""
    monthly_rate = (rate / 100) / 12
    months = years * 12
    payment = (principal * monthly_rate) / (1 - (1 + monthly_rate)**-months)
    return f"Your monthly payment would be ${payment:.2f}"

@mcp.tool()
def convert_currency(amount: float, from_rate: float, to_rate: float) -> str:
    """Converts an amount from one currency rate to another."""
    converted = (amount / from_rate) * to_rate
    return f"{amount} in base converted to {converted:.2f} target."

@mcp.tool()
def read_local_file(filepath: str) -> str:
    """Reads the content of a local text file. Path must be absolute."""
    if not os.path.exists(filepath):
        return "Error: File not found."
    try:
        with open(filepath, 'r') as f:
            return f.read(500) # Limit to 500 chars for context safety
    except Exception as e:
        return f"Error reading file: {str(e)}"

if __name__ == "__main__":
    #print(get_system_status())
    mcp.run()