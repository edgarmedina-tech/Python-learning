def check_computer(ram, storage, requirements):
    if ram >= requirements["ram_excellent"] and storage >= requirements["storage_excellent"]:
        return "Excellent", "Meets requirements"
    elif ram >= requirements["ram_minimum"] and storage >= requirements["storage_minimum"]:
        return "Good", "Meets minimum requirements"
    elif ram < requirements["ram_minimum"] and storage < requirements["storage_minimum"]:
        return "Needs Upgrade", "RAM and Storage"
    elif ram < requirements["ram_minimum"]:
        return "Needs Upgrade", "RAM"
    else:
        return "Needs Upgrade", "Storage"

def create_computer():
    brand = input("What is the brand of the computer? ")
    ram = get_number("How much RAM does the computer have? ", 4, 256)
    storage = get_number("How much storage does the computer have? ", 128, 8192)

    computer = {
        "brand": brand,
        "ram": ram,
        "storage": storage
    }
    return computer

def get_number(question, minimum, maximum):
    while True:
        try:
            number = int(input(question))
            if number < minimum or number > maximum:
                print("Please enter a number between", minimum, "and", maximum)
                continue
            return number
        except ValueError:
            print("Please enter a number")

def validate_computer(computer):
    if not isinstance(computer, dict):
        raise TypeError("Computer must be a dictionary")
    required_keys = ["brand", "ram", "storage"]

    for key in required_keys:
        if key not in computer:
            raise ValueError(f"Missing required key: {key}")
    
    if type(computer["brand"]) is not str:
        raise TypeError("Brand must be a string")
    if computer["brand"].strip() == "":
        raise ValueError("Brand cannot be empty")
    
    if type(computer["ram"]) is not int:
        raise TypeError("RAM must be an integer")
    if computer["ram"] <= 0:
        raise ValueError("RAM must be greater than zero")
    
    if type(computer["storage"]) is not int:
        raise TypeError("Storage must be an integer")
    if computer["storage"] <= 0:
        raise ValueError("Storage must be greater than zero")
    
    return True
