from flask import Flask, request, redirect, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

#Confirguração do SQLITE
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///alunos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

#Criar a instância SQLALchemy
db = SQLAlchemy(app)

#Models - Definindo um modelo (tabela)
class Aluno(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(50), unique=True)
    idade = db.Column(db.Integer)

    def __repr__(self):
        return f'<Aluno {self.nome}>' #Objeto

#Criar Banco de Dados
with app.app_context():
    db.create_all()

#Rotas
@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    nome = request.form.get('nome')
    email = request.form.get('email')
    idade = request.form.get('idade')

    novo_aluno = Aluno(nome=nome, email=email, idade=idade)
    db.session.add(novo_aluno)
    db.session.commit()

    return redirect('/')


@app.route('/')
def listar():
    alunos = Aluno.query.all()

    return render_template('lista.html', alunos=alunos)


if __name__ == '__main__':
    app.run(debug=True)