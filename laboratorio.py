import app
from flask import Flask, render_template, request, redirect, url_for, flash, Blueprint
laboratorio = Blueprint('laboratorio', __name__)


# acciones laboratorio


@laboratorio.route('/tabla_laboratorios')
def laboratorios():
    print("entro laboratorios")
    cursor = app.mysql.connection.cursor()
    cursor.execute('SELECT * FROM Laboratorio')
    data = cursor.fetchall()
    print(data)
    return render_template('admin/laboratorios.html', laboratorios=data)


@laboratorio.route('/tabla_add_laboratorio', methods=['POST'])
def add_laboratorio():
    if request.method == 'POST':
        print("entro add laboratorio")
        idLaboratorio = request.form['idLaboratorio']
        nombre = request.form['nombre']
        direccion = request.form['direccion']
        cursor = app.mysql.connection.cursor()

        # se obtienen todas las filas de la tabla
        filas = request.form['tabla'].getElementById(
            "tablaLista").getElementsByTagName("TR")

        # se itera en cada una de las filas almacenadas
        for fila in filas:
            telefono = fila.getElementsByTagName("td")[1]
            print("hola" + telefono.text)
            cursor.execute(
                'INSERT INTO telefonoLaboratorio (numero, Laboratorio_idLaboratorio) VALUES (%s,%s)', (telefono.text, idLaboratorio))
            app.mysql.connection.commit()

        cursor.execute('INSERT INTO Laboratorio (idLaboratorio, nombre, direccion) VALUES (%s, %s, %s)',
                       (idLaboratorio, nombre, direccion))
        app.mysql.connection.commit()

        flash('Laboratorio agregado correctamente')
        return redirect(url_for('/tabla_laboratorios'))


@laboratorio.route('/edit_laboratorio/<string:id>')
def edit_laboratorio(id):
    print("entro edit lab")
    cursor = app.mysql.connection.cursor()
    cursor.execute('SELECT * FROM Laboratorio WHERE idLaboratorio = {0}')


@laboratorio.route('/delete_laboratorio/<string:id>')
def delete_laboratorio(id):
    print("entro delete lab")
    cursor = app.mysql.connection.cursor()
    cursor.execute(
        'DELETE FROM Laboratorio WHERE idLaboratorio = {0}' .format(id))
    app.mysql.connection.commit()
    flash('Laboratorio borrado correctamente')
    return redirect(url_for('/tabla_laboratorios'))


@laboratorio.route('/perfilLab', defaults={'id': None})
@laboratorio.route('/perfilLab/<string:id>')
def perfilLab(id):
    if(not 'admin' in app.session):
        err = "Por favor ingrese antes de continuar"
        return redirect(url_for('login', error=err))
    else:
        if id != None:
            laboratorio = {}
            if app.session['admin'] == True:
                cursor = app.mysql.connection.cursor()
                cursor.execute(
                    'SELECT * FROM Laboratorio WHERE idLaboratorio="{0}"'.format(id))
                data = cursor.fetchall()[0]

                laboratorio['idLaboratorio'] = data[0]
                laboratorio['nombre'] = data[1]
                laboratorio['direccion'] = data[2]
                return render_template('perfilLab.html', session=app.session, laboratorio=laboratorio)

        return render_template('perfilLab.html', session=app.session,
                               laboratorio=app.session)


