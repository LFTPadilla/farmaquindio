from flask import Flask, render_template, request, redirect, url_for, flash,Blueprint
from flask_mysqldb import MySQL

app = Flask(__name__, static_url_path='')


# Configuracion de Conexion a BD
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'root'
app.config['MYSQL_PORT'] = 3306
app.config['MYSQL_DB'] = 'farmaquindiodb'
mysql = MySQL(app)

app.secret_key = 'mysecretkey'

from cliente import cliente as cliente_blueprint

app.register_blueprint(cliente_blueprint)



@app.route('/')
def inicio():
    return render_template('inicio.html')


@app.route('/<pag>')
def pag404(pag):
    return render_template('404.html', direccion=pag)




@app.route('/add_cliente', methods=['POST'])
def add_cliente():
    print("Esto es un cambio")
    if request.method == 'POST':
        cedula = request.form['cedula']
        nombre = request.form['nombre']
        telefono = request.form['telefono']
        cur = mysql.connection.cursor()
        cur.execute('INSERT INTO Cliente (cedula,nombre,telefono) VALUES (%s,%s,%s)',
                    (cedula, nombre, telefono))
        mysql.connection.commit()

        flash('Cliente agregado exitosamente')
        return redirect(url_for('Index'))


@app.route('/edit_cliente/<id>')
def edit_cliente(id):
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM Cliente WHERE cedula = {0}'.format(id))
    data = cur.fetchall()
    return render_template('edit-cliente.html', client=data[0])


@app.route('/delete_cliente/<string:id>')
def delete_cliente(id):
    cur = mysql.connection.cursor()
    cur.execute('DELETE FROM cliente WHERE cedula = {0}'.format(id))
    mysql.connection.commit()
    flash("Contacto removido", id)
    return redirect(url_for('Index'))


@app.route('/update/<id>', methods=['POST'])
def update_cliente(id):
    if request.method == 'POST':
        #cedula = request.form['cedula']
        # if cedula == id:
        nombre = request.form['nombre']
        telefono = request.form['telefono']
        cur = mysql.connection.cursor()
        cur.execute(
            'UPDATE Cliente SET nombre = %s,  WHERE cedula = %s', (nombre, telefono, id))
        mysql.connection.commit()

        flash('Cliente actualizado exitosamente')
        return redirect(url_for('Index'))
# ventas
@app.route('/ventas')
def ventas():
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM venta ')
    data = cur.fetchall()
    return render_template('ventas.html', ventas=data)


@app.route('/add_venta', methods=['POST'])
def add_venta():
    
    if request.method == 'POST':
        venta = request.form['idventa']
        fecha = request.form['fecha']
        valor = request.form['valor']
        cur = mysql.connection.cursor()
        cur.execute('INSERT INTO venta (idventa,fecha,valor) VALUES (%s,%s,%s)',
                    (idventa,fecha,valor))
        mysql.connection.commit()

        flash('Venta agregado exitosamente')
        return redirect(url_for('Index'))


@app.route('/edit_venta/<id>')
def edit_venta(id):
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM venta WHERE idventa = {0}'.format(id))
    data = cur.fetchall()
    return render_template('edit-venta.html', venta=data[0])

@app.route('/delete_venta/<string:id>')
def delete_venta(id):
    cur = mysql.connection.cursor()
    cur.execute('DELETE FROM cliente WHERE cedula = {0}'.format(id))
    mysql.connection.commit()
    flash("Contacto removido", id)
    return redirect(url_for('Index'))


# Detalle ventas
@app.route('/detalleventas')
def detalle_ventas():
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM detalleventa ')
    data = cur.fetchall()
    return render_template('detalleventas.html', detalleventas=data)


@app.route('/add_detalleventa', methods=['POST'])
def add_detalleventa():
    
    if request.method == 'POST':
        venta = request.form['idventa']
        fecha = request.form['fecha']
        valor = request.form['valor']
        cur = mysql.connection.cursor()
        cur.execute('INSERT INTO venta (idventa,fecha,valor) VALUES (%s,%s,%s)',
                    (idventa,fecha,valor))
        mysql.connection.commit()

        flash('Venta agregado exitosamente')
        return redirect(url_for('Index'))


@app.route('/edit_venta/<id>')
def edit_detalle_venta(id):
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM venta WHERE idventa = {0}'.format(id))
    data = cur.fetchall()
    return render_template('edit-venta.html', venta=data[0])

# laboratorios

@app.route('/laboratorios')
def laboratorios():
    print("entro laboratorios")


@app.route('/add_laboratorio', methods=['POST'])
def add_laboratorio():
    if request.method == 'POST':
        print("entro add laboratorio")
        idLaboratorio = request.form['idLaboratorio']
        nombre = request.form['nombre']
        telefono = request.form['telefono']
        cursor = mysql.connection.cursor()
        cursor.execute('INSERT INTO Laboratorio (idLaboratorio, nombre, telefono) VALUES (%s, %s, %s)',
                       (idLaboratorio, nombre, telefono))
        mysql.connection.commit()

        flash('Laboratorio agregado correctamente')
        return redirect(url_for('Index'))


@app.route('/edit_laboratorio/<string:id>')
def edit_laboratorio(id):
    print("entro edit lab")


@app.route('/delete_laboratorio/<string:id>')
def delete_laboratorio(id):
    print("entro delete lab")

if __name__ == '__main__':
    app.run(port=3000, debug=True)
