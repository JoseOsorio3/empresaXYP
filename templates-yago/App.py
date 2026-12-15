#import os 
#from flask import flask, render_template, request
#from supabase import create_client, Client
#from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

app = Flask(__name__)

#recuperacion de credenciales del entorno
url: str = os.getenv("")
key: str = os.getenv("")

# inicializacion del cliente de supabase
supabase:client = create_client=(url, key)

@app.route('/ ', methods=['GET'])
def inicio():
  try: 
    # 1. obtencion de datos del formulario HTML
    nombre_completo = 
request.form.get('nombre_completo')
    correo_electronico = 
request.for.get('correo_electronico')
    edad_texto = request.form.get ('edad')
    motivo_visita = request.form.get('motivo_visita')
    acepta_reglamento_valor = 
request.form.get('acepta_reglamento')

