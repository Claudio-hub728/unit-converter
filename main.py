# Help

def help_general(): # General guide

    guide = """
    =================
      General Guide
    =================

    =============================================================

    temperature --> Perform temperature conversions.
        
        Command: t

        Available units: Celsius, Fahrenheit, and Kelvin.

    =============================================================

    distance --> Perform distance conversions.

        Command: d

        Available units: Kilometers, Nautical Miles, Miles
    
    =============================================================

    """

    print(guide)

def help_temperature(): # Temperature conversion guide

    temperature = """
    =====================
      Temperature Guide
    =====================

    =============================================================

    ftoc --> Convert from Fahrenheit degrees to Celsius degrees.

    ctof --> Convert from Celsius degrees to Fahrenheit degrees.

    =============================================================

    ktoc --> Convert from Kelvin degrees to Celsius degrees.

    ctok --> Convert from Celsius degrees to Kelvin degrees.

    =============================================================

    ktof --> Convert from Kelvin degrees to Fahrenheit degrees.

    ftok --> Convert from Fahrenheit degrees to Kelvin degrees.

    =============================================================

    """

    print(temperature)

def help_distance(): # Distance conversion guide

    distance = """
    ==================
      Distance Guide
    ==================

    =============================================================

    kmtonm --> Convert from Kilometers to Nautical Miles

    nmtokm --> Convert from Nautical Miles to Kilometers

    =============================================================

    kmtomi --> Convert from Kilometers to Miles

    mitokm --> Convert from Miles to Kilometers

    =============================================================

    nmtomi --> Convert from Nautical Miles to Miles

    mitonm --> Convert from Miles to Nautical Miles

    =============================================================

    """

    print(distance)


# Unit converter 

def temperature_conversion(): # Temperature functions

        unit = input("Enter unit (ftoc, ctof | ktoc, ctok | ktof, ftok) (Type h to read command explanation): ")

        # Celsius - Fahrenheit

        if unit == "ftoc": # Fahrenheit to Celsius

            fahrenheit = input("Enter °F: ")
            fahrenheit = float(fahrenheit)
            celsius = ((float(fahrenheit) - 32) / 1.8)
            print(celsius, "°C")

        elif unit == "ctof": # Celsius to Fahrenheit

            celsius = input("Enter °C: ")
            celsius = float(celsius)
            fahrenheit = (float(celsius) * 1.8 + 32)
            print(fahrenheit, "°F")

        # Celsius - Kelvin

        elif unit == "ktoc": # Kelvin to Celsius

            kelvin = input("Enter °K: ")
            kelvin = float(kelvin)
            celsius = (float(kelvin) - 273)
            print(celsius, "°C")

        elif unit == "ctok": # Celsius to Kelvin

            celsius = input("Enter °C: ")
            celsius =  float(celsius)
            kelvin = (float(celsius) + 273)
            print(kelvin, "°K")

        # Fahrenheit - Kelvin

        elif unit == "ktof": # Kelvin to Fahrenheit

            kelvin = input("Enter °K: ")
            kelvin = float(kelvin)
            fahrenheit = ((float(kelvin) - 273) * 1.8 + 32)
            print(fahrenheit, "°F")

        elif unit == "ftok": # Fahrenheit to Kelvin

            fahrenheit = input("Enter °F: ")
            fahrenheit = float(fahrenheit)
            kelvin = (((float(fahrenheit) - 32) / 1.8) + 273)
            print(kelvin, "°K")

        # Back - Help - Quit

        elif unit == "b": # Go back to conversion selection
            quit

        elif unit == "help": # Open guide
            help_temperature()

        elif unit == "h": # Open guide
            help_temperature()
    
        else:
            print("Wrong input")
            quit

def distance_conversion():

    unit = input("Enter unit (kmtonm, nmtokm | kmtomi, mitokm | nmtomi, mitonm) (Type h to read command explanation): ")

    # Kilometers - Nautical Miles

    if unit == "kmtonm": # Kilometers to Nautical Miles

        kilometers = input("Enter Km: ")
        kilometers = float(kilometers)
        nauticalmiles = (float(kilometers) / 1.852)
        print(nauticalmiles, "Nm")

    elif unit == "nmtokm": # Nautical Miles to Kilometers

        nauticalmiles = input("Enter Nm: ")
        nauticalmiles = float(nauticalmiles)
        kilometers = (float(nauticalmiles) * 1.852)
        print(kilometers, "Km")

    # Kilometers - Miles

    elif unit == "kmtomi": # Kilometers to Miles

        kilometers = input("Enter Km: ")
        kilometers = float(kilometers)
        miles = (float(kilometers) / 1.609)
        print(miles, "Mi")

    elif unit == "mitokm": # Miles to Kilometers

        miles = input("Enter Mi: ")
        miles = float(miles)
        kilometers = (float(miles) * 1.609)
        print(kilometers, "Km")

    # Nautical Miles - Miles

    elif unit == "nmtomi": # Nautical Miles to Miles

        nauticalmiles = input("Enter Nm: ")
        nauticalmiles = float(nauticalmiles)
        miles = (float(nauticalmiles) * 1.150)
        print(miles, "Mi")

    elif unit == "mitonm": # Miles to Nautical Miles

        miles = input("Enter Mi: ")
        miles = float(miles)
        nauticalmiles = (float(miles) * 0.868)
        print(nauticalmiles, "Nm")

    # Back - Help - Quit

    elif unit == "b": # Go back to conversion selection
            quit

    elif unit == "help": # Open guide
        help_distance()

    elif unit == "h": # Open guide
        help_distance()
    
    else:
        print("Wrong input") 
        quit


while True:
    
    conversion = input("Enter conversion (Type h to read command explanation): ")

    if conversion == "t": # Temperature function calling
        temperature_conversion()

    elif conversion == "d": # Distance conversion calling
        distance_conversion()

    elif conversion == "q": # Quit
        break
    
    elif conversion == "h": # Open guide
        help_general()  

    else:
        print("Wrong input")