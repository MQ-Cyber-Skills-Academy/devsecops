import os
import connexion
from flask_sqlalchemy import SQLAlchemy

import sqlite3  

vuln_app = connexion.App(
    __name__,
    specification_dir='./openapi_specs',
    options={'swagger_url': '/swagger'}
)

db_path = os.path.join(vuln_app.root_path, 'database', 'database.db')
SQLALCHEMY_DATABASE_URI = 'sqlite:///' + db_path
vuln_app.app.config['SQLALCHEMY_DATABASE_URI'] = SQLALCHEMY_DATABASE_URI
vuln_app.app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

vuln_app.app.config['SECRET_KEY'] = 'random'
# start the db
db = SQLAlchemy(vuln_app.app)
vuln_conn = sqlite3.connect(db_path, check_same_thread=False)

vuln_app.add_api('openapi3.yml')


