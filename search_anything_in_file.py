

input_text = input("enter you search: ")
filename = 'shahroz.txt'
def check(input_text,filename):
    with open(filename,'r') as file:
        for line_number,line in enumerate(file ,start=1):
            if input_text in line:
                print(f"found {input_text} : line number {line_number} \t\t complete line \t {line.strip()} ")

check(input_text,filename)