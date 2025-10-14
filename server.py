# Aquí se importa la librería Flask para crear el servidor web, jsonify para enviar respuestas en formato JSON y request para poder recibir datos que me manden desde el cliente.
from flask import Flask, jsonify, request    

# Se importa la librería time para poder simular esperas (como si el servidor procesara algo).
import time

# Se crea la aplicación Flask,en donde básicamente será mi servidor.
app = Flask(__name__)                       

# Esta parte es una base de datos simulada con algunos usuarios de ejemplo.
users_db = {
    1: {"id": 1, "name": "Alice", "email": "alice@example.com"},
    2: {"id": 2, "name": "Bob", "email": "bob@example.com"},
    3: {"id": 3, "name": "Charlie", "email": "charlie@example.com"}
}

@app.route('/api/users/<int:user_id>', methods=['GET'])  # Aquí se define una ruta que se usa para obtener un usuario según su ID
def get_user(user_id):                                   # Esta función se ejecuta cuando alguien hace una petición GET a esa ruta
    print(f"🔵 Servidor: Recibida petición para usuario {user_id}")  # Aqui se manda un mensaje en consola indicando qué usuario se pidió
    
    # Se pausa el programa por 2 segundos para simular que el servidor está procesando
    time.sleep(2)                                       
    
    # Se busca si el usuario con ese ID existe
    user = users_db.get(user_id)                         
    if user:  # Si el usuario sí está guardado                                       
        print(f"🟢 Servidor: Enviando respuesta para usuario {user_id}")  # Lo aviso en consola
        return jsonify({"status": "success", "data": user})  # Eso devuelve la información del usuario en formato JSON
    else:   # Si el usuario no existe
        print(f"🔴 Servidor: Usuario {user_id} no encontrado")  # Manda un mensaje de error en consola
        return jsonify({"status": "error", "message": "User not found"}), 404  # Devuelve un error 404 (no encontrado)

# Aquí se define otra ruta, esta vez para crear nuevos usuarios (POST)
@app.route('/api/users', methods=['POST']) 
def create_user():  # Esta función se ejecuta cuando alguien hace una petición POST
    print("🔵 Servidor: Recibida petición para crear usuario")  # Se manda un mensaje a la consola para saber que se recibió la solicitud
    
    data = request.get_json()  # Se toman los datos que el cliente envió en formato JSON
    
    # Se verifica que el JSON tenga los campos 'name' y 'email'
    if not data or 'name' not in data or 'email' not in data:
        return jsonify({"status": "error", "message": "Missing required fields"}), 400  # Si faltan datos, devuelvo un error 400
        
    time.sleep(1)  # Simula 1 segundo de espera (como si el servidor estuviera guardando los datos)
        
    new_id = max(users_db.keys()) + 1  # Calculo un nuevo ID tomando el número más alto y sumándole 1
        
    # Creo el nuevo usuario con los datos recibidos
    new_user = {
        "id": new_id,
        "name": data['name'],
        "email": data['email']
    }
        
    users_db[new_id] = new_user   # Guardo al nuevo usuario dentro de mi “base de datos” simulada
        
    print(f"🟢 Servidor: Usuario {new_id} creado exitosamente")  # Mando un mensaje en consola indicando que se creó correctamente
    return jsonify({"status": "success", "data": new_user}), 201  # Devuelvo el usuario creado con código 201 (creado con éxito)

# Esta condición se cumple solo si ejecutamos este archivo directamente (no si se importa desde otro)
if __name__ == '__main__':                                
    print("Iniciando servidor síncrono en http://localhost:5000")  # Muestra en consola que el servidor se está iniciando
    app.run(debug=True, host='0.0.0.0', port=5000)   # Inicia el servidor Flask en modo debug, disponible en todas las IPs del equipo, en el puerto 5000
