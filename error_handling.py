import logging

# ---------------- LOGGING CONFIGURATION ----------------
logging.basicConfig(
    filename="app.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------------- CUSTOM EXCEPTION ----------------
class NegativeNumberError(Exception):
    """Raised when a negative number is provided"""
    pass


# ---------------- FUNCTION WITH EXCEPTION HANDLING ----------------
def divide_numbers(a, b):
    try:
        if a < 0 or b < 0:
            raise NegativeNumberError("Negative numbers are not allowed")

        result = a / b

    except ZeroDivisionError:
        logging.error("Division by zero attempted")
        print("❌ Error: Cannot divide by zero")

    except TypeError:
        logging.error("Invalid data type used")
        print("❌ Error: Please enter numeric values")

    except NegativeNumberError as e:
        logging.error(e)
        print(f"❌ Error: {e}")

    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        print("❌ Unexpected error occurred")

    else:
        print(f"✅ Result: {result}")

    finally:
        print("🔚 Execution completed\n")


# ---------------- SIMULATING RUNTIME ERRORS ----------------
divide_numbers(10, 2)     # Valid
divide_numbers(10, 0)     # ZeroDivisionError
divide_numbers(10, "a")   # TypeError
divide_numbers(-5, 2)     # Custom Exception
