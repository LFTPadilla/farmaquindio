from flask import Flask, render_template, request, redirect, url_for, flash,Blueprint,session
reportes = Blueprint('reportes',__name__)
from app import mysql,session

