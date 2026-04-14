""" 
Project: Functional Treat - Data Analyzer and Transformer
Description: A menu-driven program to manipulate and analyze 1D/2D list data.
"""

# Global variable to store dataset summary
dataset_summary = {"count": 0, "mean": 0.0}

def get_input_data():
    """Allows user to input a 1D list of numbers."""
    global dataset_summary
    print("\nEnter data for a 1D array (separated by spaces):")
    try:
        user_input = input().split()
        data = [float(x) for x in user_input]
        
        # Updating global variable   
        dataset_summary["count"] = len(data)
        dataset_summary["mean"] = sum(data) / len(data) if data else 0
        
        print("Data has been stored successfully!")
        return data
    except ValueError:
        print("Invalid input. Please enter numbers only.")
        return []

def display_summary_stats(data):
    """A. Utilizing built-in functions to display basic statistics."""
    if not data:
        print("No data available.")
        return
    
    print("\nData Summary:")
    print(f"- Total elements: {len(data)}")
    print(f"- Minimum value: {min(data)}")
    print(f"- Maximum value: {max(data)}")
    print(f"- Average value: {sum(data) / len(data):.2f}")

def calculate_factorial(n):
    """D. Recursion: Calculate factorial of a number."""
    if n == 0 or n == 1:
        return 1
    else:
        return n * calculate_factorial(n - 1)

def filter_data_lambda(data):
    """E. Lambda Function: Filter values above a threshold."""
    if not data:
        return []
    
    threshold = float(input("Enter a threshold value to filter out data above this value: "))
    # Using lambda with filter()
    filtered = list(filter(lambda x: x >= threshold, data))
    print(f"Filtered Data (values >= {threshold}):")
    print(filtered)
    return filtered

def get_detailed_stats(data):
    """G. Returning multiple values."""
    if not data:
        return 0, 0, 0, 0
    mini = min(data)
    maxi = max(data)
    total = sum(data)
    avg = total / len(data)
    return mini, maxi, total, avg

def sort_data_demo(data):
    """I. Sorting data (In-place vs Sorted function)."""
    if not data:
        return
    
    print("\nChoose sorting option:")
    print("1. Ascending")
    print("2. Descending")
    choice = input("Enter your choice: ")
    
    reverse_order = True if choice == '2' else False
    
    # Showcase sorted() which returns a new list
    sorted_list = sorted(data, reverse=reverse_order)
    print(f"Sorted Data: {sorted_list}")

def print_metadata(*args, **kwargs):
    """C. Using *args and **kwargs for flexible information display."""
    print("\n--- Dataset Characteristics ---")
    if args:
        print("Labels:", ", ".join(args))
    
    for key, value in kwargs.items():
        print(f"{key.capitalize()}: {value}")

def main_menu():
    """Main interface for the program."""
    data = []
    
    while True:
        print("\n" + "="*40)
        print("Welcome to the Data Analyzer and Transformer")
        print("="*40)
        print("1. Input Data")
        print("2. Display Data Summary (Built-in Functions)")
        print("3. Calculate Factorial (Recursion)")
        print("4. Filter Data by Threshold (Lambda Function)")
        print("5. Sort Data")
        print("6. Display Dataset Statistics (Return Multiple Values)")
        print("7. Exit Program")
        
        choice = input("Please enter your choice: ")
        
        if choice == '1':
            data = get_input_data()
        elif choice == '2':
            display_summary_stats(data)
        elif choice == '3':
            num = int(input("Enter a number to calculate its factorial: "))
            print(f"Factorial of {num} is: {calculate_factorial(num)}")
        elif choice == '4':
            filter_data_lambda(data)
        elif choice == '5':
            sort_data_demo(data)
        elif choice == '6':
            mini, maxi, total, avg = get_detailed_stats(data)
            # Using kwargs demonstration here
            print_metadata("Numbers", "Stats", 
                           minimum=mini, 
                           maximum=maxi, 
                           total_sum=total, 
                           average=f"{avg:.2f}")
        elif choice == '7':
            print("Thank you for using the Data Analyzer and Transformer Program. Goodbye!")
            break
        else:
            print("Invalid selection. Please try again.")

if __name__ == "__main__":
    main_menu()