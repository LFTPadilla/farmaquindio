# FarmaQuindio

Pharmacy management web application built with Python/Flask and MySQL. Team university project.

## Features

- **Inventory management** — products, laboratories, stock tracking
- **Sales & returns** — full sales flow with return handling
- **Purchase orders** — supplier order management
- **Clients & employees** — CRUD with role-based access (admin/employee)
- **Reports & analytics** — top products, expiring stock, monthly employee performance, sales charts
- **Authentication** — session-based login with role separation

## Tech Stack

- Python 3 / Flask
- MySQL + flask-mysqldb
- Jinja2 templates
- Bootstrap (Admin LTE)

## Project Structure

```
farmaquindio/
├── app.py                  # Entry point, Flask app config, auth routes
├── cliente.py              # Client blueprint
├── empleado.py             # Employee blueprint
├── producto.py             # Product blueprint
├── laboratorio.py          # Laboratory/supplier blueprint
├── venta.py                # Sales blueprint
├── devolucion.py           # Returns blueprint
├── pedido.py               # Orders blueprint
├── reportes.py             # Reports blueprint
├── templates/
│   ├── admin/              # Admin panel templates (30+ views)
│   └── empleado/           # Employee panel templates
├── SQL/
│   ├── CodigoSQL.sql        # Database schema
│   └── PoblarSQL.txt        # Seed data
└── INFO/
    └── Modelo.png           # ER diagram
```

## Running Locally

```bash
# 1. Create DB and run schema
mysql -u root -p < SQL/CodigoSQL.sql

# 2. Set environment variables
export MYSQL_USER=root
export MYSQL_PASSWORD=yourpassword
export MYSQL_DB=farmaquindiodb
export SECRET_KEY=yoursecretkey

# 3. Install dependencies and run
pip install flask flask-mysqldb
python app.py
```
