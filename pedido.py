import app
from flask import Flask, render_template, request, redirect, url_for, flash, Blueprint
pedido = Blueprint('pedido', __name__)

# acciones pedido
