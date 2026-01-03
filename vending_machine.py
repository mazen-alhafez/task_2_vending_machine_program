# Products with codes, names, prices (in SAR), and stock
products = {
    '1': {'name': 'Orange juice', 'price': 5.0, 'stock': 10},
    '2': {'name': 'Apple juice', 'price': 5.0, 'stock': 8},
    '3': {'name': 'Kinza', 'price': 4.5, 'stock': 5},
    '4': {'name': 'Tea', 'price': 4.0, 'stock': 15},
    '5': {'name': 'Coffee', 'price': 6.0, 'stock': 12},
    '6': {'name': 'Cake', 'price': 6.5, 'stock': 9},
    '7': {'name': 'Chocolate', 'price': 4.0, 'stock': 14}
}

# User's money
balance = 0.0

def show_menu():
    """Show all products"""
    print("\n" + "="*40)
    print("VENDING MACHINE - PRODUCTS")
    print("="*40)
    print("Code  Name           Price(SAR)  Stock")
    print("-"*40)
    
    # Show each product
    for code, item in products.items():
        if item['stock'] > 0:
            print(f"{code:5} {item['name']:15} SAR{item['price']:5.1f}    {item['stock']:3d}")
        else:
            print(f"{code:5} {item['name']:15} [SOLD OUT]")

def get_money():
    """Add money to balance"""
    global balance
    
    print(f"\nYour current balance: SAR{balance:.2f}")
    
    while True:
        try:
            money = input("Enter amount to add (SAR) or 'done' to stop adding: ")
            
            # Check if user wants to exit
            if money.lower() == 'exit':
                return 'exit'
            elif money.lower() == 'done':
                return 'done'
            
            # Convert to number
            money = float(money)
            
            # Check if valid amount
            if money <= 0:
                print("Error: Enter positive amount!")
                continue
            
            # Add to balance
            balance += money
            print(f"Added: SAR{money:.2f}")
            print(f"New balance: SAR{balance:.2f}")
            return 'added'
            
        except:
            print("Error: Enter valid number!")

def choose_product():
    """Let user select a product"""
    global balance
    
    while True:
        # Show menu
        show_menu()
        
        print(f"\nYour balance: SAR{balance:.2f}")
        
        # Get product code
        code = input("\nEnter product code (or 'add' to add money, 'exit' to quit): ").lower()
        
        # Check if exit command
        if code == 'exit':
            return 'exit'
        
        # Check if user wants to add more money
        if code == 'add':
            result = get_money()
            if result == 'exit':
                return 'exit'
            continue
        
        # Check if code exists
        if code not in products:
            print("Error: Invalid code!")
            continue
        
        product = products[code]
        
        # Check if in stock
        if product['stock'] <= 0:
            print(f"Sorry, {product['name']} is sold out!")
            continue
        
        # Check if enough money
        if balance < product['price']:
            need = product['price'] - balance
            print(f"Not enough money! Need SAR{need:.1f} more")
            
            # Ask to add money
            add = input("Add more money now? (yes/no): ").lower()
            if add == 'yes':
                result = get_money()
                if result == 'exit':
                    return 'exit'
            continue
        
        # Confirm purchase
        print(f"\n{product['name']} costs SAR{product['price']:.1f}")
        print(f"Your balance will be: SAR{balance - product['price']:.2f}")
        confirm = input("Confirm purchase? (yes/no): ").lower()
        
        if confirm == 'yes':
            # Take money
            balance -= product['price']
            
            # Reduce stock
            product['stock'] -= 1
            
            print(f"\n✓ DISPENSED: {product['name']}")
            print(f"Enjoy your {product['name']}!")
            return 'purchased'
        else:
            print("Purchase cancelled")
            return 'cancelled'

def give_change():
    """Give back any remaining money"""
    global balance
    
    if balance > 0:
        print(f"\nCHANGE: SAR{balance:.2f}")
        print("Take your change from the slot below.")
        balance = 0
    else:
        print("\nNo change to return.")

def main():
    """Main program"""
    print("\n" + "="*40)
    print("WELCOME TO VENDING MACHINE")
    print("="*40)
    print("Instructions:")
    print("- Type 'add' to add money anytime")
    print("- Type 'exit' to quit and get change")
    print("- Product codes: 1-7")
    print("="*40)
    
    # Get initial money
    print("\n--- ADD MONEY FIRST ---")
    while True:
        result = get_money()
        if result == 'exit':
            give_change()
            print("\nThank you! Visit again!")
            return
        elif result == 'done':
            if balance <= 0:
                print("You need to add some money first!")
                continue
            break
    
    # Main purchase loop
    while True:
        result = choose_product()
        
        if result == 'exit':
            # Exit the program
            break
        elif result == 'purchased':
            # After purchase, ask if user wants to buy more
            print(f"\nYour current balance: SAR{balance:.2f}")
            again = input("\nWould you like to buy another item? (yes/no): ").lower()
            if again != 'yes':
                break
    
    # Give change after all purchases
    give_change()
    print("\nThank you for using the vending machine!")

# Start the program
if __name__ == "__main__":
    main()