
file = open('Codingal.txt', 'r')
print("Full content of the file:")
print(file.read())
file.close()


file = open('Codingal.txt', 'r')
print("\nRead in parts:")
print(file.read(8))
file.close()


file = open('Codingal.txt', 'a')
file.write("Amo.")  
file.close()
