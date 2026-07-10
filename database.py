import psycopg2

conn=psycopg2.connect(host='localhost',port=5432,user='postgres',password='worldboss',dbname='flask_myduka')
#creating a cursor object to perform Db operations
cur=conn.cursor()
def get_products():
     cur.execute('select * from products')
     products = cur.fetchall()
     return products

products=get_products()
print(products)

def insert_products():
     cur.execute("insert into products(name,buying_price,selling_price)values('shoes',2000,2500)")
     conn.commit()

insert_products()

products=get_products()
print(products) 

cur=conn.cursor()
def get_sales():
     cur.execute('select * from sales')
     sales=cur.fetchall()
     return sales
sales=get_sales()
print(sales)

def insert_sales():
     cur.execute("insert into sales(pid,quantity)values(1,20)")
     conn.commit()
   
insert_sales()
sales=get_sales()
print(sales)   










