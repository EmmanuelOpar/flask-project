from flask import Flask,render_template,request,redirect,url_for,flash,session
from database import get_products,get_sales,get_stock,insert_products,insert_sales,insert_stock,check_available_stock,sales_per_product,sales_per_day,profit_per_product,profit_per_day,check_user_exist,insert_user
from flask_bcrypt import Bcrypt
from functools import wraps



#Flask instance
app = Flask(__name__)


#Bcrypt instance
bcrypt = Bcrypt(app)

app.secret_key = 'fwueuh2urh28r32r28ru8hwbdvbdjndekvnj'



@app.route('/')
def home():
    return render_template('index.html')

def login_required(f):
    @wraps(f)
    def protected(*args,**kwargs):
        if 'email' not in session:
            return redirect(url_for('login'))
        return f(*args,**kwargs)
    return protected






@app.route("/products")
@login_required
def products():
    products_data = get_products()
    return render_template('products.html',products_data=products_data) 


@app.route('/add_product',methods=['GET','POST'])
def add_product():
    if request.method == 'POST':
        product_name = request.form['p_name']
        buying_price = request.form['b_price']
        selling_price= request.form ['s_price']

        new_product = (product_name,buying_price,selling_price)
        insert_products(new_product)
        flash("Product added successfully",'success')
    return redirect(url_for('products'))

@app.route("/sales")
@login_required
def sales():
    sales_data = get_sales()
    products_data = get_products()
    return render_template('sales.html',sales_data=sales_data,products_data = products_data)

@app.route('/add_sale',methods=['GET','POST'])
def add_sale():
    if request.method == 'POST':
        print(request.form)
        pid          = request.form['p_id']
        s_quantity     = request.form['s_quantity']
        
        available_stock = check_available_stock(pid)

    if float(s_quantity) > available_stock:
         flash("insufficient stock",'danger')
         return redirect(url_for('sales'))

    new_sale = (pid,s_quantity)
    insert_sales(new_sale)
    flash("Sale added successfully",'success')
    return redirect(url_for('sales'))

@app.route("/stocks")
@login_required
def stocks():
    stock_data = get_stock()
    products_data = get_products()
    return render_template('stocks.html',stock_data=stock_data,products_data = products_data)

@app.route('/add_stock',methods=['GET','POST'])
def add_stock():
    if request.method == 'POST':
        pid     = request.form['p_id']
        st_quantity = request.form['st_quantity']
     

        new_stock = (pid,st_quantity)
        insert_stock(new_stock)
        flash("Stock added successfully",'success')
    return redirect(url_for('stocks'))


@app.route("/dashboard")
@login_required
def dashboard():
    sales_product = sales_per_product()
    sales_day     = sales_per_day()

    profit_product = profit_per_product()
    profit_day     = profit_per_day()


    product_names  = [i[0] for i in sales_product]
    s_product      = [float(i [1])for i in sales_product]
    p_profit       = [float(i [1]) for i in profit_product]


    dates          =[str(i [0]) for i in sales_day]
    dates_sales    =[float(i [1]) for i in sales_day]
    dates_profit   =[float(i [1])for i in profit_day]




    return render_template('dashboard.html',
            product_names = product_names,s_product=s_product,p_profit=p_profit,
            dates = dates, dates_sales=dates_sales, dates_profit=dates_profit)




@app.route("/register",methods=['GET','POST'])
def register():
    if request.method == 'POST':
        full_name      = request.form['name']
        email          = request.form['email']
        phone_number   = request.form['phone']
        password       = request.form['password']

        existing_user  = check_user_exist (email)
        if not existing_user:
           hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
           new_user = (full_name,email,phone_number,hashed_password)
           insert_user(new_user)
           flash("User registered successfully",'success')
           return redirect(url_for('login'))
        else:
          flash("User with this email already exists,login instead",'danger')    

    return render_template ('register.html')






   









@app.route("/login",methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']


        existing_user = check_user_exist(email)

        if existing_user:
            if bcrypt.check_password_hash(existing_user[-1],password):
                session['email']= email
                flash("Login successful",'success')
                return redirect(url_for('dashboard'))
            else:
                flash('Incorrect password','danger')
        else:
            flash('User not registered','danger')
    return render_template('login.html')



@app.route("/logout")
def logout():
    session.pop('email',None)
    flash("Logged out successfully",'success')
    return redirect(url_for('login'))



app.run(debug=True)