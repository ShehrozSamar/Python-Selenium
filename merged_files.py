files = [ '12.txt', '13.txt', '14.txt', '15.txt', '16.txt', '17.txt', '18.txt', '19.txt']

merged_in = 'collect_number.txt'

def merged(files, merged_in):
    with open(merged_in,'w') as put:
        for file in files:
            with open(file,'r') as read_file:
                put.write(read_file.read())
merged(files, merged_in)
print("merging done")