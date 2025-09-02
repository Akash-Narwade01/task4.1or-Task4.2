def write_and_append_to_file():
    
    
    user_data = input("Enter some data to write to the file: ")

    with open('output.txt', 'w') as file:
        file.write(user_data + '\n')

    with open('output.txt', 'a') as file:
        file.write("This is some additional data.\n")
        file.write("Appending another line.\n")

   
    print("\nFinal content of output.txt:")
    with open('output.txt', 'r') as file:
        print(file.read())

if __name__ == "__main__":
    write_and_append_to_file()