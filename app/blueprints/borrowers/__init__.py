from flask import Blueprint

borrowers_bp = Blueprint('borrowers', __name__, url_prefix='/borrowers')

from . import routes