def read_integer(prompt = "Enter an integer:", error = "Error: Wrong Input!\n", minimum = -(10**10),maximum = 10**10):
    """
    
    purpose:
    read interger from user input 

    parameters:
    prompt : prompt message, default is "Enter an integer:"
    error: error message, default is "Error: Wrong Input!"
    minimum : int, lower bond for the input, default is -10**10
    maximum : int, upper bond for the input, default is -10**10

    return:
        int : The integer entered by the user if it is valid.

    """

    while True:
        number = input(prompt)
        try:
            number = int(number)
            if number >= minimum or number <= maximum:
                return number
            else:
                print(error)
        except ValueError:
            print("Error: Only integers are allowed!")




def read_float(prompt = "Enter an number:", error = "Error: Wrong Input!\n", minimum = float("-inf"), maximum = float("-inf")):
    """
    
    purpose:
    read number from user input, default is positive value 

    parameters:
    prompt : prompt message, default is "Enter an number:"
    error: error message, default is "Error: Wrong Input!"
    minimum : float, lower bond for the input, default is float("-inf")
    maximum : float, upper bond for the input, default is float("-inf")

    return:
        int : The float-point number entered by the user if it is valid.

    """

    while True:
       
        try:
            number = float(input(prompt))
            
            if number >= minimum or number <= maximum:
                return number
            else:
                print(error)
        except ValueError:
            print("Error: Only floating-point are allowed!")



def read_integers(prompt = "Enter an integer:", error = "Error: Wrong Input!\n", minimum = -(10**10),maximum = 10**10, stop = "q", loop = 10**10):
    """
    
    purpose:
    read interger from user input 

    parameters:
    prompt : prompt message, default is "Enter an integer:"
    error: error message, default is "Error: Wrong Input!"
    minimum : int, lower bond for the input, default is -10**10
    maximum : int, upper bond for the input, default is -10**10
    stop = string, use for stopping condition indicate by user using one letter "q"
    loop = int, iteration to be execute to read "loop" number of input values

    return:
        list : A serius of the integer by the user if it is valid.

    """

    integers = []
    count = 0
    stop = str(stop)


    while True:
        integer = input(prompt)
        if integer.lower() == stop.lower():
            return integers
        try:
            integer = int(integer)
            if integer >= minimum or integer <= maximum:
                integers.append(integer)
                count += 1
                if count == loop:
                    return integers
                
            else:
                print(error)
        except ValueError:
            print("Error: Only integers are allowed!")



def read_floats(prompt = "Enter an number:", error = "Error: Wrong Input!\n", minimum = float("-inf"), maximum = float("-inf"), stop = "q", loop = 10**10):
    """
    
    purpose:
    read number from user input, default is positive value 

    parameters:
    prompt : prompt message, default is "Enter an number:"
    error: error message, default is "Error: Wrong Input!"
    minimum : float, lower bond for the input, default is float("-inf")
    maximum : float, upper bond for the input, default is float("-inf")
    stop = string, use for stopping condition indicate by user using one letter "q"
    loop = int, iteration to be execute to read "loop" number of input values

    return:
        list : A serius of the floating-point number entered by the user if it is valid.

    """

    floats = []
    count = 0
    stop = str(stop)

    while True:
        number = input(prompt)
        if number.lower() == stop.lower():
            return floats
       
        try:
            number = float(input(prompt))
            
            if number >= minimum or number <= maximum:
                floats.append(number)
                count += 1
                if count == loop:
                    return floats
                
            else:
                print(error)
        except ValueError:
            print("Error: Only floating-point number are allowed!")



def read_string(prompt = "Enter a string:"):
    return input(prompt).strip()

