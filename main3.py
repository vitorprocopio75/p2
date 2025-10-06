from flask import Flask, request, render_template

app = Flask(__name__)
@app.route("/")
def index():
    return render_template("index.html")

#/soma/valor1=<n1>/valor2=<n2>
@app.route('/soma/valor1=<int:n1>/valor2=<int:n2>')
def soma(n1,n2):
    resultado = n1 + n2
    return f"<h2>Resultado da soma: {resultado}</h2>"

@app.route('/subtrair/valor1=<int:n1>/valor2=<int:n2>')
def subtrair(n1,n2):
    resultado = n1 - n2
    return f"<h2>Resultado da subtração: {resultado}</h2>"

@app.route('/multiplica/valor1=<int:n1>/valor2=<int:n2>')
def multiplica(n1,n2):
    resultado = n1 * n2
    return f"<h2>Resultado da multiplicação: {resultado}</h2>"

@app.route('/divisao/valor1=<int:n1>/valor2=<int:n2>')
def divisao(n1,n2):
    if n2 == 0:
        return "<h2>Erro: divisão por zero não é permitida!</h2>"
    resultado = n1 / n2
    return f"<h2>Resultado da divisão: {resultado}</h2>"

if __name__ == '__main__':
    app.run(debug=True)
#valor 1 e 2<int:n1>