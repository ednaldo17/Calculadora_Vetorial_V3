from flask import Flask
from routes import init_app
from models.database import criar_tabela

app = Flask(__name__)

# --- cria o banco/
criar_tabela()

init_app(app)

if __name__ == '__main__':
    app.run(debug=True)
