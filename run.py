from app import create_app
from config import config

app = create_app()

if __name__ == '__main__':
    app.config.from_object(config['development'])
    app.run(debug=True)
