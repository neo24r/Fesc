from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import numpy as np
import logging
import traceback

app = Flask(__name__)

# Configuración
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configuración de Gemini
API_KEY = "AIzaSyBiwRfIasKBkadJ--jaXLVp412RnB5IDxs"
genai.configure(api_key=API_KEY)

class SolucionadorEcuaciones:
    """Clase para resolver sistemas de ecuaciones"""
    
    @staticmethod
    def gauss_jordan(matriz):
        """Resuelve sistema por eliminación de Gauss-Jordan"""
        try:
            matriz = np.array(matriz, dtype=float)
            n = len(matriz)
            pasos = []
            
            pasos.append("🔷 <strong>INICIANDO MÉTODO GAUSS-JORDAN</strong>")
            pasos.append(f"<strong>Matriz aumentada inicial:</strong>")
            pasos.append(SolucionadorEcuaciones.formatear_matriz_html(matriz))
            
            for i in range(n):
                # Pivoteo
                max_row = i + np.argmax(np.abs(matriz[i:, i]))
                if max_row != i:
                    matriz[[i, max_row]] = matriz[[max_row, i]]
                    pasos.append(f"<strong>Pivoteo:</strong> Fila {i+1} ↔ Fila {max_row+1}")
                    pasos.append(SolucionadorEcuaciones.formatear_matriz_html(matriz))
                
                # Normalizar
                pivote = matriz[i, i]
                if abs(pivote) < 1e-10:
                    return None, ["Sistema singular - no tiene solución única"]
                
                matriz[i] = matriz[i] / pivote
                pasos.append(f"<strong>Normalizar Fila {i+1}:</strong> ÷ {pivote:.4f}")
                pasos.append(SolucionadorEcuaciones.formatear_matriz_html(matriz))
                
                # Eliminación
                for j in range(n):
                    if i != j:
                        factor = matriz[j, i]
                        matriz[j] = matriz[j] - factor * matriz[i]
                        pasos.append(f"<strong>Eliminar Fila {j+1}:</strong> - ({factor:.4f} × Fila {i+1})")
                        pasos.append(SolucionadorEcuaciones.formatear_matriz_html(matriz))
            
            solucion = matriz[:, -1].tolist()
            pasos.append(f"<strong>✅ SOLUCIÓN ENCONTRADA:</strong> {solucion}")
            return solucion, pasos
            
        except Exception as e:
            return None, [f"Error en Gauss-Jordan: {str(e)}"]
    
    @staticmethod
    def cramer(matriz):
        """Resuelve sistema por Regla de Cramer"""
        try:
            matriz = np.array(matriz, dtype=float)
            A = matriz[:, :-1]
            B = matriz[:, -1]
            n = len(A)
            pasos = []
            
            pasos.append("🔷 <strong>INICIANDO REGLA DE CRAMER</strong>")
            pasos.append(f"<strong>Matriz de coeficientes A:</strong>")
            pasos.append(SolucionadorEcuaciones.formatear_matriz_html(A))
            pasos.append(f"<strong>Vector resultados B:</strong> {B.tolist()}")
            
            det_A = np.linalg.det(A)
            pasos.append(f"<strong>Determinante de A:</strong> Δ = {det_A:.6f}")
            
            if abs(det_A) < 1e-10:
                return None, ["Sistema singular - determinante ≈ 0"]
            
            solucion = []
            variables = ['x', 'y', 'z', 'w', 'v', 'u'][:n]
            
            for i in range(n):
                A_temp = A.copy()
                A_temp[:, i] = B
                det_temp = np.linalg.det(A_temp)
                valor = det_temp / det_A
                
                pasos.append(f"<strong>Variable {variables[i]}:</strong>")
                pasos.append(f"Matriz A_{variables[i]}:")
                pasos.append(SolucionadorEcuaciones.formatear_matriz_html(A_temp))
                pasos.append(f"Δ{variables[i]} = {det_temp:.6f}, {variables[i]} = {det_temp:.6f} / {det_A:.6f} = <strong>{valor:.6f}</strong>")
                
                solucion.append(valor)
            
            pasos.append(f"<strong>✅ SOLUCIÓN FINAL:</strong> {[f'{var}={val:.4f}' for var, val in zip(variables, solucion)]}")
            return solucion, pasos
            
        except Exception as e:
            return None, [f"Error en Cramer: {str(e)}"]
    
    @staticmethod
    def inversa(matriz):
        """Resuelve sistema por matriz inversa"""
        try:
            matriz = np.array(matriz, dtype=float)
            A = matriz[:, :-1]
            B = matriz[:, -1]
            n = len(A)
            pasos = []
            
            pasos.append("🔷 <strong>INICIANDO MÉTODO DE MATRIZ INVERSA</strong>")
            pasos.append(f"<strong>Matriz A:</strong>")
            pasos.append(SolucionadorEcuaciones.formatear_matriz_html(A))
            pasos.append(f"<strong>Vector B:</strong> {B.tolist()}")
            
            det_A = np.linalg.det(A)
            pasos.append(f"<strong>Determinante de A:</strong> {det_A:.6f}")
            
            if abs(det_A) < 1e-10:
                return None, ["Matriz no invertible - determinante ≈ 0"]
            
            A_inv = np.linalg.inv(A)
            pasos.append(f"<strong>Matriz inversa A⁻¹:</strong>")
            pasos.append(SolucionadorEcuaciones.formatear_matriz_html(A_inv))
            
            solucion = A_inv @ B
            pasos.append(f"<strong>Solución:</strong> X = A⁻¹ × B = {solucion.tolist()}")
            pasos.append(f"<strong>✅ SOLUCIÓN FINAL:</strong> {solucion.tolist()}")
            
            return solucion.tolist(), pasos
            
        except Exception as e:
            return None, [f"Error en método inversa: {str(e)}"]
    
    @staticmethod
    def formatear_matriz_html(matriz):
        """Convierte matriz a tabla HTML bonita"""
        if len(matriz.shape) == 1:
            matriz = matriz.reshape(1, -1)
        
        html = '<div class="table-responsive"><table class="table table-bordered table-sm">'
        for fila in matriz:
            html += '<tr>'
            for valor in fila:
                html += f'<td class="text-center">{valor:8.4f}</td>'
            html += '</tr>'
        html += '</table></div>'
        return html

class TutorIA:
    """Clase para generar explicaciones con IA"""
    
    @staticmethod
    def generar_explicacion(pasos, metodo, matriz):
        """Genera explicación educativa con IA"""
        try:
            model = genai.GenerativeModel('gemini-2.0-flash')
            
            pasos_texto = "\n".join([p.replace("<strong>", "").replace("</strong>", "") for p in pasos])
            
            prompt = f"""
            Eres un tutor de matemáticas universitario. Explica la solución de este sistema de ecuaciones:
            
            MÉTODO: {metodo}
            SISTEMA: {matriz}
            
            PASOS REALIZADOS:
            {pasos_texto}
            
            Por favor:
            1. Explica el método usado de manera simple
            2. Destaca los puntos clave del proceso
            3. Relaciona con aplicaciones prácticas
            4. Da consejos para entender mejor
            
            Responde en español, sé claro y motivador. Usa emojis para hacerlo amigable.
            """
            
            response = model.generate_content(prompt)
            return response.text
            
        except Exception as e:
            return f"🤖 <strong>Explicación no disponible:</strong> {str(e)}"

# Rutas principales
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/solve', methods=['POST'])
def resolver_sistema():
    """Endpoint principal para resolver ecuaciones"""
    try:
        data = request.json
        matriz = data.get('matriz')
        metodo = data.get('metodo', 'gauss_jordan')
        
        # Validar matriz
        if not matriz or len(matriz) == 0:
            return jsonify({"success": False, "error": "La matriz está vacía"})
        
        # Resolver según método
        solucionador = SolucionadorEcuaciones()
        if metodo == 'gauss_jordan':
            solucion, pasos = solucionador.gauss_jordan(matriz)
        elif metodo == 'cramer':
            solucion, pasos = solucionador.cramer(matriz)
        elif metodo == 'inversa':
            solucion, pasos = solucionador.inversa(matriz)
        else:
            return jsonify({"success": False, "error": "Método no válido"})
        
        if solucion is None:
            return jsonify({"success": False, "error": pasos[0] if pasos else "Error desconocido"})
        
        # Generar explicación con IA
        explicacion = TutorIA.generar_explicacion(pasos, metodo, matriz)
        
        return jsonify({
            "success": True,
            "solucion": solucion,
            "pasos": pasos,
            "explicacion": explicacion,
            "metodo": metodo
        })
        
    except Exception as e:
        logger.error(f"Error general: {traceback.format_exc()}")
        return jsonify({"success": False, "error": f"Error interno: {str(e)}"})

if __name__ == '__main__':
    print("🚀 Iniciando Solucionador de Ecuaciones...")
    app.run(debug=True, port=5000)