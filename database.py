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

def insert_products(product_values):
     cur.execute("insert into products(name,buying_price,selling_price)values(%s,%s,%s)",product_values)
     conn.commit()

product1 = ('juice',80,120)
product2 = ('charger',1500,2000)
insert_products(product1)
insert_products(product2)
products=get_products()
print(products) 


def get_sales():
     cur.execute('select * from sales')
     sales=cur.fetchall()
     return sales
sales=get_sales()
print(sales)

def insert_sales(sale_values):
     cur.execute("insert into sales(pid,quantity)values(%s,%s)",sale_values)
     conn.commit()

sale1=(1,50)
sale2=(2,90)     
insert_sales(sale1)
insert_sales(sale2)
sales=get_sales()
print(sales)  

def get_stock():
     cur.execute("select * from stock")
     stock=cur.fetchall()
     return stock

def insert_stock(stock_values):
     cur.execute("insert into stock(pid,stock_quantity)values(%s,%s)",stock_values)
     conn.commit()

stock1=(1,45)
stock2=(2,40)
insert_stock(stock1)
insert_stock(stock2)
stock=get_stock()
print(stock)       

def sales_per_day():
    cur.execute("""
        SELECT 
            DATE(sales.created_at) AS sale_date,
            SUM(sales.quantity * products.selling_price) AS total_sales 
        FROM sales 
        JOIN products ON sales.pid = products.id 
        GROUP BY DATE(sales.created_at)
        ORDER BY sale_date DESC;
    """)
    sales_product = cur.fetchall()
    return sales_product


sales_product = sales_per_day()
print(sales_product)


def profit_per_product():
    
    cur.execute("""
        SELECT 
            products.name AS product_name,
            SUM((products.selling_price - products.buying_price) * sales.quantity) AS total_profit
        FROM sales
        JOIN products ON sales.pid = products.id
        GROUP BY products.name
        ORDER BY total_profit DESC;
    """)
    profit_data = cur.fetchall()
    return profit_data  

profit_results = profit_per_product()
print(profit_results)

def profit_per_day():
     cur.execute("""
                 select date(sales.created_at) as sale_date,
                 sum((products.selling_price-products.buying_price)*sales.quantity)
                 from sales
                 join products on sales.pid=products.id
                 group by date(sales.created_at)
                 order by sale_date asc;                
""")
     daily_profit_data=cur.fetchall
     return daily_profit_data

daily_profits = profit_per_day()
print(daily_profits)