import os
import json
import firebase_admin
from firebase_admin import credentials, firestore

# Leer el JSON desde la variable de entorno
cred_json = os.getenv("GOOGLE_APPLICATION_CREDENTIALS_JSON")

if cred_json is None:
    raise Exception("Falta la variable de entorno GOOGLE_APPLICATION_CREDENTIALS_JSON")

cred = credentials.Certificate(json.loads(cred_json))

# Inicializar Firebase solo una vez
if not firebase_admin._apps:
    firebase_admin.initialize_app(cred)

db = firestore.client()