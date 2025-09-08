from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    sabores_destaques = [
        {
            'imagem': 'imagens/Cafe.jpeg',
            'alt': 'Sorvete de Café',
            'titulo': 'Chocolate',
            'descricao': 'Clássico e irresistível.',
            'preco': '15,00'
        },
        {
            'imagem': 'imagens/Chocomenta.jpeg',
            'alt': 'Sorvete de Menta com Chocolate',
            'titulo': 'Toffe',
            'descricao': 'Clássico e irresistível.',
            'preco': '12,00'
        },
        {
            'imagem': 'imagens/Morango.jpeg',
            'alt': 'Sorvete de Morango',
            'titulo': 'Mocassin',
            'descricao': 'Clássico e irresistível.',
            'preco': '9,00'
        },
        {
            'imagem': 'imagens/chocolate.jpeg',
            'alt': 'Sorvete de Chocolate',
            'titulo': 'Menta com Chocolate',
            'descricao': 'Refrescante e marcante.',
            'preco': '9,00'
        }
    ]
    return render_template('index.html', sabores=sabores_destaques)

@app.route('/sabores')
def sabores():
    sabores_tradicionais = ['Chocolate', 'Morango', 'Baunilha']
    sabores_especiais = ['Limão Siciliano', 'Caramelo Salgado']
    return render_template(
        'sabores.html',
        tradicionais=sabores_tradicionais,
        especiais=sabores_especiais
    )

if __name__ == '__main__':
    app.run(debug=True)

