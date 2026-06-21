from flask import Flask, render_template
import socket
app = Flask(__name__)
HOST = "192.168.100.5"    ## Ip del servidor
PORT = 12345              ## Puerto del servidor

def leer_sensor():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((HOST, PORT))
            data = s.recv(1024).decode().strip()
            print("RECIBIDO:", data)
            ejeX, ejeY = data.split(',')
            ejeX = float(ejeX.replace('X:', ''))
            ejeY = float(ejeY.replace('Y:', ''))
            
            #CALIBRACION Data Bruta: Se aplica a todas las vistas por igual, mejorando lo implementado anteriormente en ETAPA1
            ejeX = ejeX * -1
            ejeY = ejeY * -1
            
            return ejeX, ejeY

    except Exception as e:
        print("ERROR:", e)
        return 0, 0

@app.route('/')
def index():
    ejeX, ejeY = leer_sensor() #Orden en los ejes 
    return render_template('index.html', ejeX=ejeX, ejeY=ejeY)

# vista dos y vista 3 ultimas agregadas

@app.route('/vista-dos') 
def vista_dos():
    ejeX, ejeY = leer_sensor()
    return render_template('vista2.html', ejeX=ejeX, ejeY=ejeY)

@app.route('/vista-tres')
def vista_tres():
    ejeX, ejeY = leer_sensor()
    return render_template('vista3.html', ejeX=ejeX, ejeY=ejeY)
    
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
