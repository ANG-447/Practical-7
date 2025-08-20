from MyFileReader import *
from Rectangle import *

def print_rectangles(rectangles):
    for i in range(len(rectangles)):
        print("\n{:s}{:d}".format("Rectangles", i+1))
        print("{:10s}:{:.2f}".format("Width",rectangles[i].get_width()))
        print("{:10s}:{:.2f}".format("Height",rectangles[i].get_height()))
        print("{:10s}:{:.2f}".format("Area",rectangles[i].get_area()))
        print("{:10s}:{:.2f}".format("Perimeter",rectangles[i].get_perimeter()))

def process_retangles(contents):
    rectangles = []

    for i in range(len(contents)):
        width,height = contents[i].strip().split()
        try:
            width = float(width)
            height = float(height)
        except ValueError:
            print("Invalid width or height....")
        else:
            rectangles.append(Rectangle(width,height))
    print_rectangles(rectangles)

def main():
    try:
        file = open_file(read_filename(),"r")
    except:
        print("\nError: Something went wrong while opening the file!")
    else:
        try:
            contents = read_file(file)
        except IndexError:
            print("\nError: Something went wrong while opening the file!")
        else:
            if len(contents) == 0:
                print("\nError: the File is Empty!")
            else:
                process_retangles(contents)
        finally:
            file.close()

main()

       