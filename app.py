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
from venta import venta as venta_blueprint
from pedido import pedido as pedido_blueprint

app.register_blueprint(cliente_blueprint)
app.register_blueprint(laboratorio_blueprint)
app.register_blueprint(empleado_blueprint)
app.register_blueprint(venta_blueprint)
app.register_blueprint(pedido_blueprint)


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
            ventas={}
            for i in range(1,13):
                consulta = "SELECT SUM(valor) FROM `venta` WHERE fecha BETWEEN '2019-"+str(i)+"-01' AND '2019-"+str(i)+"-31'"
                cur = mysql.connection.cursor()
                cur.execute(consulta)
                data = cur.fetchall()
                if data[0][0]!=None:
                    ventas[str(i)] = data[0]
                else:
                    ventas[str(i)] = "0"
            print(ventas)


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

if __name__ == '__main__':
    app.run(port=3000, debug=True)
