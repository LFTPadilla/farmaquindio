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
