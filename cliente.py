from flask import Flask, render_template, request, redirect, url_for, flash,Blueprint,session
cliente = Blueprint('cliente',__name__)
from app import mysql

# clientes
@cliente.route('/tabla_clientes')
def tabla_clientes():
    print("ENTRO A TABLA CLIENTES")
    if not 'admin' in session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login',error=err))
    else:
       
        cur = mysql.connection.cursor()
        cur.execute('SELECT * FROM Cliente ')
        data = cur.fetchall()
        return render_template('clientes.html', clientes=data)
    

@cliente.route('/add_cliente', methods=['POST'])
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
        return redirect(url_for(laborio.tabla_laboraio))


@cliente.route('/edit_cliente/<id>')
def edit_cliente(id):
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM Cliente WHERE cedula = {0}'.format(id))
    data = cur.fetchall()
    return render_template('edit-cliente.html', client=data[0])


@cliente.route('/delete_cliente/<string:id>')
def delete_cliente(id):
    cur = mysql.connection.cursor()
    cur.execute('DELETE FROM cliente WHERE cedula = {0}'.format(id))
    mysql.connection.commit()
    flash("Contacto removido", id)
    return redirect(url_for('Index'))


@cliente.route('/update/<id>', methods=['POST'])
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

