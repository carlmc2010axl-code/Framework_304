from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return '<a href="/suma">SUMA</a>'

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
