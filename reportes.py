from app import mysql, session
from flask import Flask, render_template, request, redirect, url_for, flash, Blueprint, session
reportes = Blueprint('reportes', __name__)



#Reporte Empleado de los tres mejores empleados del mes
@reportes.route('/empleado_del_mes')
def empleado_del_mes():
    print("entra reporte")
    if not 'admin' in session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login', error=err))
    else:
        if session['admin'] == True:
   
            cur = mysql.connection.cursor()
            cur.execute("""
            SELECT em.cedula,em.primerNombre, em.primerApellido,SUM(valor)  FROM empleado em
            INNER JOIN venta ve ON ve.Empleado_cedula = em.cedula
            WHERE ve.fecha BETWEEN '2019-01-01' AND '2019-01-31'
            GROUP BY em.cedula,em.primerNombre, em.primerApellido
            ORDER BY SUM(valor) DESC LIMIT 3
            """)
            data = cur.fetchall()

            return render_template('admin/empleado_del_mes.html',session = session,empleados=data)

        else:
            return render_template('empleado/home.html', session=session, error="No tiene los permisos para acceder a esta página")



# reporte productos devueltos
@reportes.route('/productos_devueltos')
def productos_devueltos():
    print("entra reporte")
    if not 'admin' in session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login', error=err))
    else:
        if session['admin'] == True:

            cur = mysql.connection.cursor()
            cur.execute("""
            SELECT idPedido, em.primerNombre,em.segundoNombre,pe.fechaCompra,pe.valor FROM Pedido pe
            INNER JOIN Empleado em ON pe.Empleado_cedula = em.cedula
            SELECT """)
            data = cur.fetchall()

            return render_template('admin/productos_devueltos.html', session=session, productos=data)

        else:
            return render_template('empleado/home.html', session=session, error="No tiene los permisos para acceder a esta página")


# reporte productos pedidos
reportes.route('/productos_pedidos')


def productos_pedidos():
    print("entra reporte")
    if not 'admin' in session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login', error=err))
    else:
        if session['admin'] == True:

            cur = mysql.connection.cursor()
            cur.execute("""
            SELECT * FROM DetallePedido dp
            INNER JOIN ProductoLaboratorio pl ON dp.ProductoLaboratorio_idProductoLaboratorio = pl.idProductoLaboratorio """)
            data = cur.fetchall()
            print(data)

            return render_template('admin/productos_pedidos.html', session=session, pedidos=data)

        else:
            return render_template('empleado/home.html', session=session, error="No tiene los permisos para acceder a esta página")


# reporte compras clientes
@reportes.route('/clientes_compras')
def clientes_compras():
    print("entra reporte")
    if not 'admin' in session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login', error=err))
    else:
        if session['admin'] == True:

            cur = mysql.connection.cursor()
            cur.execute("""
            SELECT idPedido, em.primerNombre,em.segundoNombre,pe.fechaCompra,pe.valor FROM Pedido pe
            INNER JOIN Empleado em ON pe.Empleado_cedula = em.cedula
            SELECT """)
            data = cur.fetchall()
            print(data)

            return render_template('admin/clientes_compras.html', session=session, clientes=data)

        else:
            return render_template('empleado/home.html', session=session, error="No tiene los permisos para acceder a esta página")

