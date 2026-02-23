from flask import Flask, render_template, request, redirect, url_for
from models.database import init_db
from models.desejo import Desejo

app = Flask(__name__)

# Inicializa o banco
init_db()

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/desejos', methods=['GET', 'POST'])
def desejos():
    desejo_selecionado = None

    if request.method == 'POST':
        titulo = request.form['titulo-desejo']
        data = request.form['data-conclusao']
        imagem = request.form['imagem']
        id_form = request.form.get('id-desejo')

        if id_form:  # Atualizar desejo existente
            desejo = Desejo.obter_por_id(int(id_form))
            if desejo:
                desejo.titulo = titulo
                desejo.data = data
                desejo.imagem = imagem
                desejo.atualizar()
        else:  # Criar novo desejo
            desejo = Desejo(titulo, data, imagem)
            desejo.salvar()

        return redirect(url_for('desejos'))

    # GET request
    desejos = Desejo.obter_desejos()
    return render_template('desejo.html', desejos=desejos, desejo_selecionado=desejo_selecionado)

@app.route('/delete/<int:idDesejo>')
def delete(idDesejo):
    desejo = Desejo.obter_por_id(idDesejo)
    if desejo:
        desejo.excluir()
    return redirect(url_for('desejos'))

@app.route('/update/<int:idDesejo>')
def update(idDesejo):
    desejo_selecionado = Desejo.obter_por_id(idDesejo)
    desejos = Desejo.obter_desejos()
    return render_template('desejo.html', desejos=desejos, desejo_selecionado=desejo_selecionado)

if __name__ == '__main__':
    app.run(debug=True)