f1=open('demo.txt','r')
print(f1.read())
f2=open('demo.txt','w')
f2.write("Hello, World!")
f2.close()
f2=open('demo.txt','r')
print(f2.read())

f3=open('demo.txt','a')
f3.write("This is an appended line.")
f3.close()
f4=open('demo.txt','r')
print(f4.read())



f5=open('demo.txt','r')
f6=open('demo2.txt','w')
for i in f5.read():
    f6.write(i)
f2.close()

print("File copied successfully.")