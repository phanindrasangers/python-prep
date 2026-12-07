### Write a Python script to read an application log file and print every line.


# file = open("app.log", "r")

# for line in file:
#     print(line.strip())

# file.close()


# file = open("app.log", "r")

# for i in file: 
#     print(i.strip())

# file.close()



## print all lines 

with open("app.log","r") as file:
    for i in file:
        print(i.strip())


## Lines Count 

count = 0

with open("app.log","r") as file:
    for i in file:
        count += 1
print ("Number of Lines" , count)



### Error Count 

error_count = 0

with open("app.log","r") as file:
    for i in file:
        if "ERROR" in i.upper():
            error_count += 1 
print ("error Count:",error_count)



### Search Word 

search_word = "Database"

found = False 

with open("app.log","r") as file:
    for i in file:
        if search_word in i:
            found = True 
            print ("Line Found", i.strip())

if not found:
    print ("Word not Found")


####  


names = ["Apple", "Google", "Microsoft"]

for index, name in enumerate(names, start=0):
    print(index, name)



### Enumarate line Numbers 

err_count = 0

with open("app.log", "r") as file:

    print("====================Enumaration Starts=======================")

    for line_number, line in enumerate(file, start=1):

        print(line_number, line.strip())

        if "ERROR" in line.upper():
            err_count += 1
            print("Error Found:",line_number, line.strip())
            print("------------------------")
print ("Total Error Count : ", err_count)




############### Count Occureneces ############## 


log_count = { 
    "INFO": 0,
    "ERROR": 0,
    "WARNING": 0
}

with open("app.log","r") as file: 
    for line in file:
        line = line.upper()
        for level in log_count:
            log_count[level] += line.count(level)

for level,count in log_count.items():
    print(f"{level}: {count}")