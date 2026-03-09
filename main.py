import random
import string

def generate_password_by_chars(special, num, lower, upper):
    password = list()
    for i in range(special):
        password.append(random.choice(string.punctuation))

    for i in range(num):
        password.append(random.choice(string.digits))

    for i in range(upper):
        password.append(random.choice(string.ascii_uppercase))

    for i in range(lower):
        password.append(random.choice(string.ascii_lowercase))

    random.shuffle(password)
    final = ''.join(password)
    return final


def generate_password_by_length(length):
    if length % 4 == 0:
        chars = int(length / 4)
        password = generate_password_by_chars(chars, chars, chars, chars)
    else:
        chars = int(length // 4)
        extra = int(length % 4)
        password = generate_password_by_chars(chars, chars, chars, chars + extra)
    return password

def check_if_valid_number(value):
    try:
        if int(value) >= 0:
            return True
    except ValueError:
        return False
    
   
def main():
    running = True

    title = "Password Generator\n---------------------" 
    start_options = "Generate By Length (l)\nGenerate By Characters (c)\nMore Information (i)\nQuit (q)\n"
    

    print(title)
    while running:
        choice = input(start_options).lower()

        if choice == "q":
            running = False
        elif choice == "l":
            while True:
                length = input("Enter desired length (>=4): ")
                if check_if_valid_number(length):
                    length = int(length)
                    if length < 4:
                        print("Password must be at least 4 characters.")
                    else:
                        print(generate_password_by_length(length))

                        generate_again = input("Generate Another Password? y/n ").lower()
                        if generate_again == "y":
                            pass
                        elif generate_again == "n":
                            break
                        else:
                            print("Not a valid option, returning to menu.")
                            break
                else:
                    print("You must enter a positive numeric value.")
        elif choice == "c":
            while True:
                values = ["special characters", "numbers", "lowercase letters", "uppercase letters"]
                gen_nums = []
                for value in values:
                    amount = input(f"Enter number of {value}: ")
                    while not check_if_valid_number(amount):
                        print("You must enter a positive numeric value.")
                        amount = input(f"Enter number of {value}: ")
                    
                    gen_nums.append(int(amount))
                print(generate_password_by_chars(gen_nums[0], gen_nums[1], gen_nums[2], gen_nums[3]))
                generate_again = input("Generate Another Password? y/n ").lower()
                if generate_again == "y":
                    pass
                elif generate_again == "n":
                    break
                else:
                    print("Not a valid option, returning to menu.")
                    break
        elif choice == 'i':
            print("Generate by Length: \nAllows you to choose the length you would like your password to be. It will then provide a password with an equal number of special characters, numbers, and upper and lowercase letters. If the password is not divisible by 4, extra uppercase letters will be added.\n")
            print("Generate by Characters: \nAllows you to choose how many of each character type you would like in your password.\n")
        else:
            print(f"{choice} is not a valid input, please enter a valid input.")

    print("Thank you for using my password generator, goodbye.")
        
        

main()
