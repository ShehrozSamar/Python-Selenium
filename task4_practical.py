with open('20_website.txt','r') as file:
    data = file.readlines()
    for i in data:
        print(i.strip('\n'))