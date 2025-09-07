from flask import Flask, url_for, render_template

 #iniciando
app = Flask(__name__)  

 #rotas
@app.route('/')
def home():
   return render_template("index.html")

def pedidos():
   return render_template("pedidos.html")

def promocoes():
   return render_template("promocoes.html")

def sabores():
   return render_template("sabores.html")


if __name__ == "__main__":
    app.run(debug=True)
