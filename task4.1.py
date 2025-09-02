def read_sample_file():
 
    try:
        with open('sample.txt', 'r') as file:
            print("Content of sample.txt:")
            for line in file:
                print(line, end='')
    except FileNotFoundError:
        print("Error: The file 'sample.txt' was not found.")

if __name__ == "__main__":
    read_sample_file()