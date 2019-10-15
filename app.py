from flask import Flask, render_template
from flask_mysqldb import MySQL

app = Flask(__name__)


#Configuracion de Conexion a BD
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'farmaquindiodb'


mysql = MySQL(app)



@app.route('/')
def Index():
    return render_template('index.html')

@app.route('/add_producto')
def add_producto():
    return 'add Producto'

@app.route('/edit_producto')
def edit_producto():
    return 'edit Producto'

@app.route('/delete_producto')
def delete_producto():
    return 'delete Producto'


if __name__ == '__main__':
    app.run(port=3000,debug=True)