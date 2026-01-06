import mysql.connector as c

con = c.connect(host="something", username="something", password="something", database="something")
curser = con.cursor()
select_query = "select * from orders orderby orderid desc limit 15"
result = curser.execute(select_query)
con.commit()
for i in result:
    print(i)
con.close()