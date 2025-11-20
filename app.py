# import os
# files=os.listdir()
# file_extension=set()
# for file in files:
#     start=file.index(".")+1
#     file_extension.add(file[start:])
# print(file_extension)
# for extension in file_extension:
#     try:
#         folder_name=extension.upper()
#         os.makedirs(folder_name)
#     except:
#         print("folder already saved")








    # print(data)
    # return "hello"

# class student:
#     name="soundraya collage"

#     def __init__(self,name,rollno):
#         self.name=name
#         self.rollno=rollno
#     def greed(self):
#         return f"{self.name},{self.rollno}"

#     @classmethod
#     def getcollagename(cls):
#         return cls.name
#     @staticmethod
#     def marks():
#         marks=[76,87,98,67,87,77]
#         avg=sum(marks) /len(marks)
#         return f"average:,{avg}"
#     @staticmethod
#     def cgpa(*marks):
#         avg=sum(marks) / len(marks)
#         cgpa=avg/9.5
#         return f"cgpa,{round(cgpa,2)}"


# @app.route("/class")
# def call_student():
#     s=student("pradeep",59)
#     return s.greed()

# @app.route("/marks")
# def call_marks():
#     return student.marks()

# @app.route("/cgpa")
# def call_cgpa():
#     return student.cgpa(76,87,98,67,87,77)

# if __name__ =="__main__":
#     print(student.getcollagename())
#     print(student.marks())
#     print(student.cgpa(76,87,98,67,87,77))
#     app.run(debug=True)

# n=int(input())
# for i in range(1,n+1):
#     print("*"*i)
# for j in range(n,0,-1):
#     print("*"*j)
    

# n=int(input())
# s=1
# while s<=n:
#     print("*"*s)
#     s=s+1
# s=n
# while s>=1:
#     print("*"*s)
#     s=s-1
