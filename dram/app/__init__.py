import os

from flask import Flask
from flask_bootstrap import Bootstrap
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'}

app = Flask(__name__)

# SECRET_KEY must be set as an environment variable in PythonAnywhere's
# "Web" tab → "Environment variables" section so sessions survive reloads.
# Falls back to a random key in development (sessions reset on restart).
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or os.urandom(24)

db_info = {
    'host': 'localhost',
    'database': 'dram',
    'psw': os.environ['psw'],
    'user': 'postgres',
    'port': '',
}
app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"postgresql://{db_info['user']}:{db_info['psw']}"
    f"@{db_info['host']}/{db_info['database']}"
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Use an absolute path so the upload folder works regardless of the
# working directory PythonAnywhere starts the WSGI process from.
app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static', 'whisky_images')

bootstrap = Bootstrap(app)
db = SQLAlchemy(app)
migrate = Migrate(app, db)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

from app import models, routes  # noqa: E402, F401
