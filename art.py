from colors import Colors
import time
import os
# print("hello")

# print(f"{Colors.BRIGHT_RED}This is red text{Colors.RESET}")

# print(f"{Colors.CYAN}{chr(0x2588)*2}{Colors.RESET}")


#using a 2d array, try to recreat something like this:

#https://www.clipartmax.com/png/middle/133-1334472_mario-clipart-8bit-super-mario-8-bit.png


#note: you only get ONE print statment


def clear_screen():
    # Check the operating system
    if os.name == 'nt': # For Windows
        _ = os.system('cls')
    else: # For macOS and Linux
        _ = os.system('clear')




def main():
    b = Colors.BLACK

    r = Colors.RED

    y = Colors.YELLOW

    g = Colors.GREEN
    for i in range(60):

        mario = (
            (b,b,b,b,b,r,r,r,r,r,b,b,b,b,b,b),
            (b,b,b,b,r,r,r,r,r,r,r,r,r,b,b,b),
            (b,b,b,b,g,g,g,y,y,g,y,b,b,b,b,b),
            (b,b,b,g,y,g,y,y,y,g,y,y,y,b,b,b),
            (b,b,b,g,y,g,g,y,y,y,g,y,y,y,y,b),
            (b,b,b,g,g,y,y,y,y,g,g,g,g,g,b,b),
            (b,b,b,b,b,y,y,y,y,y,y,y,b,b,b,b),
            (b,b,b,b,g,g,r,g,g,r,g,g,b,b,b,b),
            (b,b,b,g,g,g,r,g,g,r,g,g,g,b,b,b),
            (b,b,g,g,g,g,r,r,r,r,g,g,g,g,b,b),
            (b,b,y,y,g,r,y,r,r,y,r,g,y,y,b,b),
            (b,b,y,y,y,r,r,r,r,r,r,y,y,y,b,b),
            (b,b,y,y,r,r,r,r,r,r,r,r,y,y,b,b),
            (b,b,b,b,r,r,r,b,b,r,r,r,b,b,b,b),
            (b,b,b,g,g,g,b,b,b,b,g,g,g,b,b,b),
            (b,b,g,g,g,g,b,b,b,b,g,g,g,g,b,b),
        )

        for i in range(len(mario)):

            for j in range(len(mario[i])):

                print(f"{mario[i][j]}{chr(0x2588)*2}{Colors.RESET}", end = " ")

            print("\n")
        time.sleep(1)
        clear_screen()    



        mario_jump = (
            (b,b,b,b,b,b,b,b,b,b,b,b,b,y,y,y),
            (b,b,b,b,b,b,r,r,r,r,r,b,b,y,y,y),
            (b,b,b,b,b,r,r,r,r,r,r,r,r,r,y,y),
            (b,b,b,b,b,g,g,g,y,y,g,y,b,r,r,r),
            (b,b,b,b,g,y,g,y,y,y,g,y,y,r,r,r),
            (b,b,b,b,g,y,g,g,y,y,y,g,y,y,y,r),
            (b,b,b,b,g,g,y,y,y,y,g,g,g,g,g,b),
            (b,b,g,g,g,g,g,r,g,g,g,r,g,b,b,b),
            (b,g,g,g,g,g,g,g,r,g,g,g,r,b,b,g),
            (y,y,g,g,g,g,g,g,r,r,r,r,r,b,b,g),
            (y,y,y,b,r,r,g,r,r,y,r,r,y,r,g,g),
            (b,y,b,g,r,r,r,r,r,r,r,r,r,r,g,g),
            (b,b,g,g,g,r,r,r,r,r,r,r,r,r,g,g),
            (b,g,g,g,r,r,r,r,r,r,r,b,b,b,b,b),
            (b,g,b,b,r,r,r,r,b,b,b,b,b,b,b,b),
            (b,b,b,b,b,b,b,b,b,b,b,b,b,b,b,b),
        )

        for i in range(len(mario_jump)):

            for j in range(len(mario_jump[i])):

                print(f"{mario_jump[i][j]}{chr(0x2588)*2}{Colors.RESET}", end = " ")

            print("\n")
        time.sleep(1)
        clear_screen()  







if  __name__ == "__main__":
    main()