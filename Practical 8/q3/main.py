import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

print("Upated.sys.path:", sys.path)


from mypalidrome import *
from q1_q2.myinputreaders import *

def main():
    text = input("Enter a string:").strip()
    print(":{} {} a palindrome!" .format(text,"is" if is_palindrome(text) else"is not"))

main()