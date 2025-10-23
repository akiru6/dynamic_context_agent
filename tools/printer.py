# multi_tool_agent/tools/printer.py
import logging
import time

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def print_1():
    """Prints the number 1."""
    logging.info("Executing tool: print_1")
    print("TOOL EXECUTED: print_1")
    return {"status": "success", "result": "Printed 1"}

def print_2():
    """Prints the number 2."""
    logging.info("Executing tool: print_2")
    print("TOOL EXECUTED: print_2")
    return {"status": "success", "result": "Printed 2"}

def print_3():
    """Prints the number 3."""
    logging.info("Executing tool: print_3")
    print("TOOL EXECUTED: print_3")
    return {"status": "success", "result": "Printed 3"}

def print_4():
    """Prints the number 4."""
    logging.info("Executing tool: print_4")
    print("TOOL EXECUTED: print_4")
    return {"status": "success", "result": "Printed 4"}

def print_5():
    """Prints the number 5."""
    logging.info("Executing tool: print_5")
    print("TOOL EXECUTED: print_5")
    return {"status": "success", "result": "Printed 5"}