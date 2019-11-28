from flask import Flask, render_template, request, redirect, url_for, flash, Blueprint
pedido = Blueprint('pedido', __name__)
from app import mysql,session


#pedidos
@pedido.route('/tabla_pedidos')
def tabla_pedidos():
    if not 'admin' in session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login',error=err))
    else:
        if session['admin'] == True:
            cur = mysql.connection.cursor()
            cur.execute("""
            SELECT idPedido, em.primerNombre,em.segundoNombre,pe.fechaCompra,pe.valor FROM Pedido pe
            INNER JOIN Empleado em ON pe.Empleado_cedula = em.cedula
            """)
            data = cur.fetchall()

            return render_template('admin/tabla_pedidos.html',session = session,pedidos=data)
        else:
            return render_template('empleado/home.html',session = session, error="No tiene los permisos para acceder a esta página")




@pedido.route('/pedido/<id>')
def pedidoid(id):
    if not 'admin' in session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login',error=err))
    else:
        if session['admin'] == True:
            if id != None:
                cli={}
                cur = mysql.connection.cursor()
                cur.execute('SELECT * FROM pedido WHERE idpedido="{0}"'.format(id))
                data = cur.fetchall()
                print(data)
                if len(data)>0:
                    data = data[0]
                    cli['idpedido'] = data[0]
                    cli['primerNombre'] = data[1]
                    cli['segundoNombre'] = data[2]
                    
                    return render_template('admin/edit_pedido.html',session = session,pedido=cli)
            else:
                return redirect(url_for('pedido.tabla_pedidos'))
        else:
            return render_template('empleado/home.html',session = session, error="No tiene los permisos para acceder a esta página")

            
@pedido.route('/edit_perfil',methods=['POST'])
def edit_pedido():
    if not 'admin' in session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login',error=err))
    else:
        if session['admin'] == True:
            if request.method == 'POST':
                consulta = """
                UPDATE pedido
                SET primerNombre ='{0}', segundoNombre='{1}', primerApellido='{2}',segundoApellido='{3}'
                WHERE idpedido='{4}';
                """.format(request.form['primerNombre'],request.form['segundoNombre'],request.form['primerApellido'],request.form['segundoApellido'],request.form['idpedido'])
                cur = mysql.connection.cursor()
                cur.execute(consulta)
                mysql.connection.commit()
                return redirect(url_for('pedido.tabla_pedidos'))
            else:
                return render_template('empleado/home.html',session = session, error="No recibió nada para editar")
        else:
            return render_template('empleado/home.html',session = session, error="No tiene los permisos para acceder a esta página")






@pedido.route('/add_pedido', methods=['POST', 'GET'])
def add_pedido():
    if not 'admin' in session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login',error=err))
    else:
        if session['admin'] == True:
            if request.method == 'POST':
                cur = mysql.connection.cursor()
                consulta = """INSERT INTO `pedido` (  idpedido,primerNombre, segundoNombre, primerApellido, segundoApellido) VALUES (NULL,'{0}', '{1}', '{2}', '{3}')""".format(request.form['primerNombre'],request.form['segundoNombre'], request.form['primerApellido'], request.form['segundoApellido'])
                print (consulta)
                cur.execute(consulta)
                mysql.connection.commit()
            
                return redirect(url_for('pedido.tabla_pedidos'))
                
            else:
                return render_template('admin/new_pedido.html',session = session)
        else:
            return render_template('empleado/home.html',session = session, error="No tiene los permisos para acceder a esta página")



@pedido.route('/delete_pedido/<string:id>')
def delete_pedido(id):
    if not 'admin' in session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login',error=err))
    else:
        if session['admin'] == True:    
            cur = mysql.connection.cursor()
            cur.execute('DELETE FROM pedido WHERE idpedido = {0}'.format(id))
            mysql.connection.commit()
            flash("Contacto removido", id)
            return redirect(url_for('pedido.tabla_pedidos'))
        else:
            return render_template('empleado/home.html',session = session, error="No tiene los permisos para acceder a esta página")



