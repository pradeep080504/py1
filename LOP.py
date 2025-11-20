import pymysql
server_connect=pymysql.connect(host="localhost",port=3308,user="root",password="",database="institute",cursorclass=pymysql.cursors.DictCursor)
# print("server connected successfully")
query_executer=server_connect.cursor()
def create_database():
    query_executer.execute("create database institute")
    print("database created successfully!!!")
# create_database()    
def create_table():
    query="""create table Student(
                    ID INTEGER PRIMARY KEY AUTO_INCREMENT,
                    STUDENT_FIRST_NAME VARCHAR(20),
                    STUDENT_LAST_NAME VARCHAR(20),
                    STUDENT_AGE INTEGER(20)
                    )"""
    query_executer.execute(query)
    print("table created successfully")     
# create_table()    
def insert_data(first_name,last_name,age):
    query="insert into student values('',%s,%s,%s)"
    value=(first_name,last_name,age)
    query_executer.execute(query,value)
    server_connect.commit()
    print("student data inserted successfully")
# insert_data("vaibhav","vk",24)    
# insert_data("suresh","gk",23)
# insert_data("ganesh","y",30)
#for delete data 
def delete_data(id):
    query=f"delete from student where id={id}"
    query_executer.execute(query)
    server_connect.commit()
    print("student deleted successfully")
delete_data(1)   
def retrive_student_data():
    query="select * from student"
    query_executer.execute(query)
    all_data=query_executer.fetchall()
    return all_data
# print(retrive_student_data()) 

def update_student(id,student_first_name,student_last_name,student_age):
    query="UPDATE student set student_first_name=%s,student_last_name=%s,student_age=%s where id=%s"
    values=(student_first_name,student_last_name,student_age,id)
    query_executer.execute(query,values)
    server_connect.commit()
    print("updated successfully")
update_student(3,"manish","k",45)




