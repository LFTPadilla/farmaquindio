from app import mysql, session
from flask import Flask, render_template, request, redirect, url_for, flash, Blueprint
devolucion = Blueprint('devolucion', __name__)

# acciones devolucion
@devolucion.route('/tabla_devoluciones')
def tabla_laboratorios():
    if not 'admin' in session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login', error=err))
    else:
        if session['admin'] == True:
            cur = mysql.connection.cursor()
            cur.execute('SELECT * FROM Devolucion ')
            data = cur.fetchall()

            return render_template('admin/tabla_devoluciones.html', session=session, devoluciones=data)
        else:
            return render_template('empleado/home.html', session=session, error="No tiene los permisos para acceder a esta página")

@devolucion.route('/add_devolucion', methods=['POST', 'GET'])
def add_devolucion():
    if not 'admin' in session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login', error=err))
    else:
        if session['admin'] == True:
            if request.method == 'POST':
                print("entro add devolucion")
                cursor = mysql.connection.cursor()

                return redirect(url_for('devolucion.tabla_devoluciones'))

            else:
                return render_template('admin/new_devolucion.html', session=session)
        else:
            return render_template('empleado/home.html', session=session, error="No tiene los permisos para acceder a esta página")
