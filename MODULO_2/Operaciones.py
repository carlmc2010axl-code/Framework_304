from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return """'<a href="/suma">SUMA</a>'
            '<a href="/resta">RESTA</a>'
            '<a href="/Multiplicacion">MULTIPLICACION</a>'
            '<a href="/Division">DIVISION</a>'
"""
@app.route("/suma")
def sumar():
    
    numero1 = 5
    numero2 = 3
    resultado = numero1 + numero2
    return f"""
        <h1>Suma de dos numeros con flask y jinja</h1>
        <br>
        <h1>{numero1} + {numero2} = {resultado}</h1>
"""
@app.route("/resta")
def restar():
    
    numero1 = 5
    numero2 = 3
    resultado = numero1 - numero2
    return f"""
        <h1>Resta de dos numeros con flask y jinja</h1>
        <br>
        <h1>{numero1} - {numero2} = {resultado}</h1>
"""
@app.route("/Multiplicacion")
def multiplicar():
    
    numero1 = 5
    numero2 = 3
    resultado = numero1 * numero2
    return f"""
        <h1>Multiplicacion de dos numeros con flask y jinja</h1>
        <br>
        <h1>{numero1} * {numero2} = {resultado}</h1>
"""
@app.route("/Division")
def dividir():
    
    numero1 = 5
    numero2 = 3
    resultado = numero1 / numero2
    return f"""
        <h1>Division de dos numeros con flask y jinja</h1>
        <br>
        <h1>{numero1} / {numero2} = {resultado}</h1>
"""
@app.route("/")
def inicio():
    return 