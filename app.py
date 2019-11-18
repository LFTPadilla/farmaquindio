from flask import Flask, render_template, request, redirect, url_for, flash, Blueprint, session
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
from laboratorio import laboratorio as laboratorio_blueprint
from empleado import empleado as empleado_blueprint

app.register_blueprint(cliente_blueprint)
app.register_blueprint(laboratorio_blueprint)
app.register_blueprint(empleado_blueprint)


@app.route('/',methods=['POST','GET'])
def home():
    if 'error' in  request.form : 
        error = request.form['error']
    else:
        error=None
    if not 'admin' in session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login',error=err))
    else:
        if session['admin'] == True:
            return render_template('admin/home.html',session = session,error = error)
        else:
            return render_template('empleado/home.html',session = session,error = error)



@app.route('/login', methods=['POST','GET'])
def login():
    error = None
    
    if request.method == 'POST':
        cur = mysql.connection.cursor()
        consulta = 'SELECT * FROM Empleado WHERE email="{0}" AND password="{1}"'.format(request.form['email'],request.form['password'])
        
        cur.execute(consulta)
        data = cur.fetchall()
        
        if len(data)>0:
            data = data[0]
            session['email'] = data[5]
            session['nombreCompleto'] = data[1] +" "+ data[2] +" "+  data[3] +" "+data[4]
            session['cedula'] = data[0]    
            session['primerNombre'] = data[1]
            session['segundoNombre'] = data[2]
            session['primerApellido'] = data[3]
            session['segundoApellido'] = data[4]
            

            if request.form['email'] == 'felipe@gmail.com' and request.form['password'] == '1234':
                session['admin'] = True
            else:
                session['admin'] = False
            
            return redirect(url_for('home'))
        else:
            error = 'Credenciales invalidas.'
    if request.method == 'GET':
        error = request.args.get('error')

    return render_template('login.html', error=error)

@app.route('/logout')
def logout():
    session.pop('cedula', None)
    session.pop('nombreCompleto', None)
    session.pop('primerNombre', None)
    session.pop('segundoNombre', None)
    session.pop('primerApellido', None)
    session.pop('segundoApellido', None)
    session.pop('idEmpleado', None)
    session.pop('admin', None)
      
    return redirect(url_for('login'))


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
                    (venta, fecha, valor))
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
                    (venta, fecha, valor))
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
    pass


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
