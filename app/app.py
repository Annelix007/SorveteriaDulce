from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'sua_chave_secreta'  # Troque por uma chave secreta forte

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

@app.route('/promocoes')
def promocoes():
    promocoes = [
        {
            'nome': 'Sorvete de Lavanda',
            'preco': 19.00,
            'imagem': 'imagens/Lavanda.jpeg'
        },
        {
            'nome': 'Sorvete de Toffe',
            'preco': 19.00,
            'imagem': 'imagens/Toffe.jpeg'
        },
        {
            'nome': 'Sorvete de Castanha',
            'preco': 19.00,
            'imagem': 'imagens/Castanha.jpeg'
        },
        {
            'nome': 'Sorvete de Biscoito',
            'preco': 19.00,
            'imagem': 'imagens/Biscoito.jpeg'
        }
    ]
    return render_template('promocoes.html', promocoes=promocoes)

@app.route('/confirmar_adicao', methods=['POST'])
def confirmar_adicao():
    nome = request.form['nome']
    preco = request.form['preco']
    imagem = request.form['imagem']
    return render_template('confirmar_adicao.html', nome=nome, preco=preco, imagem=imagem)

@app.route('/adicionar_carrinho', methods=['POST'])
def adicionar_carrinho():
    produto = {
        'nome': request.form['nome'],
        'preco': float(request.form['preco']),
        'imagem': request.form['imagem']
    }
    carrinho = session.get('carrinho', [])
    carrinho.append(produto)
    session['carrinho'] = carrinho
    return redirect(url_for('pedidos'))

@app.route('/remover_carrinho', methods=['POST'])
def remover_carrinho():
    idx = int(request.form.get('idx'))
    carrinho = session.get('carrinho', [])
    if 0 <= idx < len(carrinho):
        carrinho.pop(idx)
        session['carrinho'] = carrinho
    return redirect(url_for('pedidos'))

@app.route('/pedidos')
def pedidos():
    carrinho = session.get('carrinho', [])
    return render_template('pedidos.html', carrinho=carrinho)

if __name__ == '__main__':
    app.run(debug=True)


