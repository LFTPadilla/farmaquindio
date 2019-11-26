from flask import Flask, render_template, request, redirect, url_for, flash, Blueprint
laboratorio = Blueprint('laboratorio', __name__)
import app



# acciones laboratorio


@laboratorio.route('/tabla_laboratorios')
def laboratorios():
    print("entro laboratorios")
    cursor = app.mysql.connection.cursor()
    cursor.execute('SELECT * FROM Laboratorio')
    data = cursor.fetchall()
    return render_template('admin/laboratorios.html', laboratorios=data)


@laboratorio.route('/tabla_add_laboratorio', methods=['POST'])
def add_laboratorio():
    if request.method == 'POST':
        print("entro add laboratorio")
        idLaboratorio = request.form['idLaboratorio']
        nombre = request.form['nombre']
        telefono = request.form['telefono']
        cursor = app.mysql.connection.cursor()
        cursor.execute('INSERT INTO Laboratorio (idLaboratorio, nombre, telefono) VALUES (%s, %s, %s)',
                       (idLaboratorio, nombre, telefono))
        app.mysql.connection.commit()

        flash('Laboratorio agregado correctamente')
        return redirect(url_for('/laboratorios'))


@laboratorio.route('/tabla_edit_laboratorio/<string:id>')
def edit_laboratorio(id):
    print("entro edit lab")
    cursor = app.mysql.connection.cursor()
    cursor.execute('SELECT * FROM Laboratorio WHERE idLaboratorio = {0}')


@laboratorio.route('/tabla_delete_laboratorio/<string:id>')
def delete_laboratorio(id):
    print("entro delete lab")
