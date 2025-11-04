file_read = open('Codingal1.txt','r')
print("File in Read Mode -")
print(file_read.read())
file_read.close()

file_write = open('Codingal1.txt','w')
file_write.write("File in writing mode....")
file_write.write("Hi! I am Virat. I am 12 years old")
file_write.close()

file_append = open('Codingal1.txt','a')
file_append.write("\n File in append mode....")
file_append.write("Hi! I am Virat. I am 12 years old")
file_append.close()