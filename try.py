#a,b=4,5
#try:
 #   print(a+b)
#except:
 #   print(a+b)
#else:
#    print("success")
#finally:
 #   print("executed")


# c=2
# a=[1,2,3,4]
# try:
#     a.append(4)
#     c.isupper()
# except:
#l=[1,2,3,4]
# d={id:1,"name":"danil"}
# try:
#     #print(int(l))
#     #print(d("age"))
#     #print(l.isupper())
#     print(l(10))
# except AttributeError as a:
#     print(f"the code raised an attribute error with {a}")
# except ValueError as v:
#     print(f"the code raised an value error with {v}")
# except NameError as n:
#     print(f"the code raised an name error with {n}")
# except IndexError as i:
#     print(f"the code raised an index error with {i}")
# except KeyError as k:
#     print(f"the code raised an key error with {k}")
# except TypeError as t:
#     print(f"the code raised an type error with {t}")


# a,b=5,6
# try:
#    raise Exception("dont use a variable with name a")
# except:
#     print(a+b)

# def add(a,b):
#     return (a+b)
# assert add(4,5)==9,"success"
# print("assertion is success")


# -----------file handilin----------------
# mode: x , w , a , r
# method: open(),read(),write(),close()
# try:
#    open("document.text","x")
# except:
#     print("file created successfuly")
# file=open("document.text","w")
# file.write("hi am adding the file line\nsecond line\nthird line")
# print("write text add successfuly")
# file=open("document.text","a")
# file.write("hi am adding the file line\nsecond line\nthird line")
# print("write text add successfuly")
# file=open("document.text","r")
# print(file.readlines()) # read will give the all line /readline give the first line/readlines give all in singal line                                   
# file.close()
# import os  # gobal method to delete the file 
# os.remove("document.text")
# a=int(input())
# for n in range(1,a+1):
#    open(f"{n}nov2025.text","x")
#import os
# for n in range(30):
#     filename=f"{n}document.test"
#     if os.path.exists(filename):
#         os.remove(f"{n}document.text")
#         print("delete")
#     else:
#         print("not geting")
# import os

# for n in range(1,31):
#     filename = f"{n}document.text"   # or .txt if needed
#     if os.path.exists(filename):
#         os.remove(filename)
#         print("Deleted:", filename)
#     else:
#         print("Not found:", filename)
# import os
# for n in range(1,31):
#     a=F"{n}nov-2025.txt"
    

#     os.remove(a)
# import os
# for n in range(1,31):
#     file=open("document.text","x")

# file=open("document.text","w")
# file.write("hi pradeep \n hello man\n looking good")
# file.close()
# file=open("document.text","r")
# print(file.readlines())
# import os
# os.remove("document.text")



# file=open("test1.py","x")
# file.close()
# os.remove(a)

# try:
#     open("pradeep.text","x")
# except:
#     print("file cretade successfull")
# file=open("pradeep.text","w")
# file.write("hi i am pradeep\n i live in banglore\ni am an bca gradute")

def create_file(filename,university,degree):
    old_file=open("pradeep.text","x")
    name=old_file.read().replace("pradeep",filename)
    u=name.replace("bangalor",university)
    d=u.replace("mca",degree)
    new_file=open(f"{filename}.text","a")
    new_file.write(d)
    return "file create successfuly"
create_file("kiran","boston","BE")

