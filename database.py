import psycopg2

#estsblishing a data base connection
conn = psycopg2.connect(host='localhost',port=5432,user='postgres',password='67466676',dbname='flask_myduka')

#creating a cursor object to perform db operations
cur=conn.cursor()


def get_products():
    cur.execute("select * FROM products")
    products = cur.fetchall()
    return products

#products = get_products()
#print(products)

#cur.execute("DELETE FROM products WHERE name = 'shoes'")
#conn.commit()


def insert_products(product_values):
    cur.execute("insert into products(name,buying_price,selling_price)values(%s,%s,%s)",product_values)
    conn.commit()

#product1 = ('juice',80,120)
#product2 = ('charger',1500,1200)
#insert_products(product1)
#insert_products(product2)

#products = get_products()
#print(products)


#def get_sales():
 #   cur.execute("select * FROM sales")
  #  sales = cur.fetchall()
   # return sales

#sales = get_sales()
#print(sales)

#cur.execute("""
#SELECT column_name, data_type
#FROM information_schema.columns
#WHERE table_name = 'sales';
#""")

#print(cur.fetchall())

def insert_sales(sales_value):
    cur.execute("insert into sales(pid, s_quantity)values(%s,%s)",sales_value)
    conn.commit()

#sales1 = (1,5,"7/10/2026")
#sales2 = (2,5,"7/10/2026")

#insert_sales(sales1)
#insert_sales(sales2)

def get_sales():
    cur.execute("SELECT * FROM sales")
    return cur.fetchall()

#print(get_sales())
#print(get_products())

#sales per product
def sales_per_product():
    cur.execute("""
    SELECT
        products.name,
        SUM(products.selling_price * sales.quantity) AS total_sales
    FROM products
    JOIN sales
    ON sales.pid = products.id
    GROUP BY products.name;
    """)
    return cur.fetchall()

#print(sales_per_product())

#sales per day
def sales_per_day():
    cur.execute("""
SELECT
created_at,
SUM (selling_price * quantity) AS total_sales
FROM products
JOIN sales
ON products.id = sales.pid
GROUP BY created_at;
""")
    return cur.fetchall()

#print(sales_per_day())

#profit per product
def profit_per_product():
    cur.execute("""
SELECT
products.name,
SUM(
(products.selling_price - products.buying_price)
* sales.quantity
) AS total_profit
FROM products
JOIN sales
ON products.id = sales.pid
GROUP BY products.name;
""")
    return cur.fetchall()

#print(profit_per_product())

#profit per day
def profit_per_day():
    cur.execute("""
SELECT
sales.created_at,
(products.selling_price - products.buying_price)
* sales.quantity AS total_profit
FROM products
JOIN sales
ON products.id = sales.pid;
""")
    return cur.fetchall()
#print(profit_per_day())
    

#cur.execute("DELETE FROM sales")
#conn.commit()

def get_stock():
    cur.execute("select * FROM stock")
    stock = cur.fetchall()
    return stock

#stock = get_stock()
#print(stock)


def insert_stock(stock_value):
   cur.execute("INSERT INTO stock (pid, stock_quantity) VALUES (%s,%s)",stock_value)
   conn.commit()

#insert_stock()

#class student
#identity = student

#state = Adm_number , Class , index_number , 
 #     house , enrollment_year

#Behaviour Attend class , Does Assingments

#class phone
#identity = phone
  
#state = brand


def check_available_stock(pid):
    cur.execute("select sum(stock_quantity) from stock where pid = %s",(pid,))
    total_stock = cur.fetchone()[0] or 0

    cur.execute("select sum(quantity)from sales where pid = %s",(pid,))
    total_sold = cur.fetchone()[0] or 0

    return total_stock - total_sold


def insert_user (user_details):
    cur.execute("insert into users(full_name,email,phone_number,password)values(%s,%s,%s,%s)",user_details)
    conn.commit()

def check_user_exist (email):
     cur.execute("select * from users where email = %s ",(email,))    
     user = cur.fetchone()
     return user



#user = check_user_exist ('patrickjane@gmail.com')
#print(user)