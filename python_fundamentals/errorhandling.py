# # # # Missing colon
# # # if x > 5  # SyntaxError
# # #     print("Big number")

# # # Division by zero
# # result = 10 / 0  # ZeroDivisionError

# # # Variable doesn't exist
# # print(score)  # NameError

# # # Wrong type
# # "hello" + 5  # TypeError



# import pandas as pd
# from pathlib import Path
# from helpers import calculate_total, format_currency

# # Define project paths
# BASE_DIR = Path(__file__).resolve().parent
# DATA_PATH = BASE_DIR / "data" / "sales.csv"
# OUTPUT_DIR = BASE_DIR / "output"

# try:
#     # Read sales data
#     df = pd.read_csv(DATA_PATH)

#     # Validate and convert data
#     df["quantity"] = pd.to_numeric(df["quantity"])
#     df["price"] = pd.to_numeric(df["price"])

#     # Validate business rules
#     if (df["quantity"] < 0).any():
#         raise ValueError("Quantity cannot be negative")

#     if (df["price"] < 0).any():
#         raise ValueError("Price cannot be negative")

#     # Calculate revenue
#     totals = []

#     for index, row in df.iterrows():
#         total = calculate_total(row["quantity"], row["price"])
#         totals.append(total)

#     df["total"] = totals
#     grand_total = df["total"].sum()

# except FileNotFoundError:
#     print("Error: Sales file not found")

# except pd.errors.EmptyDataError:
#     print("Error: Sales file is empty")

# except KeyError as error:
#     print(f"Error: Missing column {error}")

# except ValueError as error:
#     print(f"Error: Invalid data - {error}")

# except PermissionError:
#     print("Error: File access denied")

# except Exception as error:
#     print(f"Unexpected error: {error}")

# else:
#     # Execute only after successful processing
#     print("Sales analysis successful!")
#     print(f"Grand Total: {format_currency(grand_total)}")

#     # Export report
#     try:
#         OUTPUT_DIR.mkdir(exist_ok=True)
#         df.to_csv(OUTPUT_DIR / "sales_report.csv", index=False)
#         print("Report saved successfully")

#     except OSError as error:
#         print(f"Report export failed: {error}")

# finally:
#     print("Execution completed")