from flask import Flask, render_template, request, redirect, url_for
from models.database import init_db
from models.desejo import Desejo

app = Flask(__name__)

init_db()

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/desejos', methods=['GET', 'POST'])
def desejos():
    if request.method == 'POST':
        titulo = request.form['titulo-desejo']
        data = request.form['data-conclusao']
        imagem = request.form['imagem']
        desejo = Desejo(titulo, data, imagem)
        desejo.salvar()
        return redirect(url_for('desejos'))

    desejos = Desejo.obter_desejos()
    return render_template('desejo.html', desejos=desejos)

@app.route('/delete/<int:idDesejo>')
def delete(idDesejo):
    desejo = Desejo.id(idDesejo)
    desejo.excluir()
    return redirect(url_for('desejos'))

@app.route('/update/<int:idDesejo>', methods=['GET', 'POST'])
def update(idDesejo):
    if request.method == 'POST':
        titulo = request.form['titulo-desejo']
        data = request.form['data-conclusao']
        imagem = request.form['imagem']
        desejo = Desejo(titulo, data, imagem, idDesejo)
        desejo.atualizar()
        return redirect(url_for('desejos'))

    desejos = Desejo.obter_desejos()
    desejo_selecionado = Desejo.id(idDesejo)
    return render_template(
        'desejo.html',
        desejos=desejos,
        desejo_selecionado=desejo_selecionado
    )

if __name__ == '__main__':
    app.run(debug=True)