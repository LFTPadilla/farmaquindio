from flask import Flask, render_template, request, redirect, url_for, flash,Blueprint
empleado = Blueprint('empleado',__name__)
from app import mysql,session





@empleado.route('/perfil', defaults={'id': None})
@empleado.route('/perfil/<id>')
def perfil(id):    
    if not 'admin' in session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login',error=err))
    else:
        if id != None:
            emp = {}
            if session['admin'] == True:
                cur = mysql.connection.cursor()
                cur.execute('SELECT * FROM Empleado WHERE cedula="{0}"'.format(id))
                data = cur.fetchall()[0]
                
                emp['cedula'] = data[0]
                emp['primerNombre'] = data[1]
                emp['segundoNombre'] = data[2]
                emp['primerApellido'] = data[3]
                emp['segundoApellido'] = data[4]
                emp['email'] = data[5]
                return render_template('perfil.html',session = session,empleado=emp)

        return render_template('perfil.html',session = session,empleado=session)
            

@empleado.route('/edit_perfil',methods=['POST'])
def edit_perfil(id):
    if not 'admin' in session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login',error=err))
    else:
        consulta = """
        UPDATE empleado
        SET email='{0}', primerNombre ='{1}', segundoNombre='{2}', primerApellido='{3}',segundoApellido='{4}'
        WHERE cedula='{5}';
        """.format(request.form['email'],request.form['primerNombre'],request.form['segundoNombre'],request.form['primerApellido'],request.form['segundoApellido'],request.form['cedula'])
        cur = mysql.connection.cursor()
        cur.execute(consulta)
        mysql.connection.commit()

        session['email'] = request.form['email']
        session['nombreCompleto'] = request.form['primerNombre']+" "+request.form['segundoNombre']+" "+request.form['primerApellido']+" "+request.form['segundoApellido']
        session['primerNombre'] = request.form['primerNombre']
        session['segundoNombre'] = request.form['segundoNombre']
        session['primerApellido'] = request.form['primerApellido']
        session['segundoApellido'] = request.form['segundoApellido']
        

        return redirect(url_for('empleado.perfil'))


# empleados
@empleado.route('/tabla_empleados')
def tabla_empleados():
    if not 'admin' in session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login',error=err))
    else:
        if session['admin'] == True:

            cur = mysql.connection.cursor()
            cur.execute('SELECT * FROM Empleado ')
            data = cur.fetchall()
            return render_template('admin/tabla_empleados.html',session = session,empleados=data)
        else:
            return render_template('empleado/home.html',session = session, error="No tiene los permisos para acceder a esta página")

    


@empleado.route('/add_empleado', methods=['POST','GET'])
def add_empleado():    
    if request.method == 'POST':
        cedula = request.form['cedula']
        nombre = request.form['nombre']
        telefono = request.form['telefono']
        cur = mysql.connection.cursor()
        cur.execute('INSERT INTO empleado (cedula,nombre,telefono) VALUES (%s,%s,%s)',
                    (cedula, nombre, telefono))
        mysql.connection.commit()

        flash('empleado agregado exitosamente')
        return redirect(url_for('empleado.tabla_empleados'))
    else:
        return redirect(url_for('empleado.tabla_empleados'))



@empleado.route('/delete_empleado/<string:id>')
def delete_empleado(id):
    if not 'admin' in session:
        err = "Por favor ingrese para poder continuar."
        return redirect(url_for('login',error=err))
    else:
        if session['admin'] == True:
            cur = mysql.connection.cursor()
            cur.execute('DELETE FROM Empleado WHERE cedula = {0}'.format(id))
            mysql.connection.commit()
            flash("Contacto removido", id)
            return redirect(url_for('Index'))
        else:
            return render_template('empleado/home.html',session = session, error="No tiene los permisos para acceder a esta página")



@empleado.route('/update/<id>', methods=['POST'])
def update_empleado(id):
    if request.method == 'POST':
        #cedula = request.form['cedula']
        # if cedula == id:
        nombre = request.form['nombre']
        telefono = request.form['telefono']
        cur = mysql.connection.cursor()
        cur.execute(
            'UPDATE Empleado SET nombre = %s,  WHERE cedula = %s', (nombre, telefono, id))
        mysql.connection.commit()

        flash('empleado actualizado exitosamente')
        return redirect(url_for('Index'))

