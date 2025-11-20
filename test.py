# import pymysql
# server_connect=pymysql.connect(host="localhost",port=3308,root="user",password="")
# # print("server connect successfuly")
# query_excution=server_connect.cursor()
# def create_database():
#     query_excution.execute("create databses institution")
#     print("create successfuly")
# # create_database()   
# def create_table():
#     query=""""create student table(
#     id integer primary key auto_increment,
#     student_first_name varchar(20),
#     student_last_name varchar(20),
#     student_age integer(20)
#     )"""
#     query_excution.execute(query)
#     print("created table successfuly")
# create_table()