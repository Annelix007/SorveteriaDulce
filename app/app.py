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
            'titulo': 'Menta com Chocolate',
            'descricao': 'Refrescante e marcante.',
            'preco': '9,00'
        },
        {
            'imagem': 'imagens/Morango.jpeg',
            'alt': 'Sorvete de Morango',
            'titulo': 'Morango',
            'descricao': 'O clássico sabor da fruta.',
            'preco': '9,00'
        },
        {
            'imagem': 'imagens/Toffe.jpeg',
            'alt': 'Sorvete de Toffe',
            'titulo': 'Toffe',
            'descricao': 'Um sabor clássico e viciante.',
            'preco': '12,00'
        },
        {
            'imagem': 'imagens/Brownie.jpeg',
            'alt': 'Sorvete de Brownie',
            'titulo': 'Brownie',
            'descricao': 'Pedaços de brownie com um toque de chocolate.',
            'preco': '14,00'
        },
        {
            'imagem': 'imagens/Biscoito.jpeg',
            'alt': 'Sorvete de Biscoito',
            'titulo': 'Biscoito',
            'descricao': 'A doçura do biscoito em forma de sorvete.',
            'preco': '10,00'
        }
    ]
    return render_template('index.html', sabores=sabores_destaques)

@app.route('/sabores')
def sabores():
    sabores_tradicionais = ['Chocolate', 'Morango', 'Baunilha', 'Café']
    sabores_especiais = ['Limão Siciliano', 'Caramelo Salgado', 'Amora', 'Biscoito', 'Brownie', 'Castanha', 'Chocomenta', 'Lavanda', 'Toffe']
    
    return render_template(
        'sabores.html',
        tradicionais=sabores_tradicionais,
        especiais=sabores_especiais
    )

if __name__ == '__main__':
    app.run(debug=True)


