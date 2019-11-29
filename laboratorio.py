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


@laboratorio.route('/tabla_add_laboratorio', methods=['POST', 'GET'])
def add_laboratorio():
    if not 'admin' in app.session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login', error=err))
    else:
        if app.session['admin'] == True:
            if request.method == 'POST':
                print("entro add laboratorio")
                cursor = app.mysql.connection.cursor()
                cursor.execute(
                    'SELECT * FROM Laboratorio WHERE idLaboratorio="{0}" OR direccion="{1}" '.format(request.form['idLaboratorio'], request.form['direccion']))
                data = cursor.fetchall()
                print(' esto entra: ', data)

                if len(data) == 0:

                    idLaboratorio = request.form['idLaboratorio']
                    nombre = request.form['nombre']
                    direccion = request.form['direccion']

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

                else:
                    error = 'El codigo o la direccion ya se encuentran registrados'
                    return render_template('admin/tabla_laboratorios.html', error=error)

            else:
                return render_template('admin/tabla_laboratorios.html', session=app.session)
        else:
            return render_template('empleado/home.html', session=app.session, error="No tiene los permisos para acceder a esta página")


@laboratorio.route('/edit_laboratorio/<string:id>')
def edit_laboratorio(id):
    if not 'admin' in app.session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login', error=err))
    else:
        if request.method == 'POST':
            print("entro edit lab")
            cursor = app.mysql.connection.cursor()
            cursor.execute(
                'UPDATE Laboratorio SET nombre = "{0}", direccion ="{1}" '.format(request.form['nombre'], request.form['direccion']))
            app.mysql.connection.commit()

        if app.session['admin'] == True:
            return redirect(url_for('laboratorio.tabla_laboratorios'))
        else:
            return redirect(url_for('laboratorio.perfilLab'))


@laboratorio.route('/delete_laboratorio/<string:id>')
def delete_laboratorio(id):
    print("entro delete lab")
    if not 'admin' in app.session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login', error=err))
    else:
        if request.method == 'POST':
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

                telefonos = agendaTelefonica(id)
                print(telefonos)
                return render_template('admin/perfilLab.html', session=app.session, laboratorio=laboratorio, telefonos=telefonos)

        return render_template('admin/perfilLab.html', session=app.session, laboratorio=app.session, telefonos=telefonos)


def agendaTelefonica(id):
    print("entro agenda")
    cursor = app.mysql.connection.cursor()
    cursor.execute(
        'SELECT * FROM telefonoLaboratorio WHERE Laboratorio_idLaboratorio="{0}"'.format(id))
    data = cursor.fetchall()
    print('los datos: ' ,data)
    return data[0]
