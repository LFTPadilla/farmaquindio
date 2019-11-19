from flask import Flask, render_template, request, redirect, url_for, flash,Blueprint
venta = Blueprint('venta',__name__)
from app import mysql,session



# ventas
@venta.route('/ventas')
def ventas():
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM venta ')
    data = cur.fetchall()
    return render_template('ventas.html', ventas=data)


@venta.route('/add_venta', methods=['POST'])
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
        return redirect(url_for('empledo/home'))


@venta.route('/edit_venta/<id>')
def edit_venta(id):
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM venta WHERE idventa = {0}'.format(id))
    data = cur.fetchall()
    return render_template('edit-venta.html', venta=data[0])


@venta.route('/delete_venta/<string:id>')
def delete_venta(id):
    cur = mysql.connection.cursor()
    cur.execute('DELETE FROM cliente WHERE cedula = {0}'.format(id))
    mysql.connection.commit()
    flash("Contacto removido", id)
    return redirect(url_for('Index'))


# Detalle ventas
@venta.route('/detalleventas')
def detalle_ventas():
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM detalleventa ')
    data = cur.fetchall()
    return render_template('detalleventas.html', detalleventas=data)


@venta.route('/add_detalleventa', methods=['POST'])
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


@venta.route('/edit_venta/<id>')
def edit_detalle_venta(id):
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM venta WHERE idventa = {0}'.format(id))
    data = cur.fetchall()
    return render_template('edit-venta.html', venta=data[0])
