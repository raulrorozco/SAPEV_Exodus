from app import create_app
from config import config

app = create_app()
app.config.from_object(config['development'])
