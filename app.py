from flask import Flask, render_template, request, redirect,url_for, flash
from flask_mysqldb import MySQL

app = Flask(__name__,static_url_path='')


#Configuracion de Conexion a BD
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'farmaquindiodb'
mysql = MySQL(app)


#Settings
app.secret_key = 'mysecretkey'


@app.route('/')
def inicio():
    return render_template('inicio.html')

@app.route('/<pag>')
def pag404(pag):
    return render_template('404.html',direccion=pag)


@app.route('/clientes')
def clientes():
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM cliente')
    data = cur.fetchall()
    return render_template('clientes.html',clientes=data)


@app.route('/add_cliente',methods = ['POST'])
def add_cliente():
    if request.method == 'POST':
        cedula = request.form['cedula']
        nombre = request.form['nombre']
        telefono = request.form['telefono']
        cur = mysql.connection.cursor()
        cur.execute('INSERT INTO cliente (cedula,nombre,telefono) VALUES (%s,%s,%s)',(cedula,nombre,telefono))
        mysql.connection.commit()

        flash('Cliente agregado exitosamente')
        return redirect(url_for('Index'))
        


@app.route('/edit_cliente/<id>')
def edit_cliente(id):
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM cliente WHERE cedula = {0}'.format(id))
    data = cur.fetchall()
    return render_template('edit-cliente.html',client=data[0])


@app.route('/update/<id>',methods = ['POST'])
def update_cliente(id):
    if request.method == 'POST':
        #cedula = request.form['cedula']
        #if cedula == id:
        nombre = request.form['nombre']
        telefono = request.form['telefono']
        cur = mysql.connection.cursor()
        cur.execute('UPDATE cliente SET nombre = %s, telefono = %s WHERE cedula = %s',(nombre,telefono,id))
        mysql.connection.commit()

        flash('Cliente actualizado exitosamente')
        return redirect(url_for('Index'))


@app.route('/delete_cliente/<string:id>')
def delete_cliente(id):
    cur = mysql.connection.cursor()
    cur.execute('DELETE FROM cliente WHERE cedula = {0}'.format(id))
    mysql.connection.commit()
    flash("Contacto removido",id)
    return redirect(url_for('Index'))


if __name__ == '__main__':
    app.run(port=3000,debug=True)