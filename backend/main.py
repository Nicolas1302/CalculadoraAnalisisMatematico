from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware # Agregamos esto
from pydantic import BaseModel
from typing import List
import sympy as sp

app = FastAPI(title="API de Matemáticas")

# Configuramos CORS para permitir que React se comunique con Python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # En desarrollo permitimos todo
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ... (acá sigue el resto de tu código de MatrizRequest para abajo)

# Inicializamos la app
app = FastAPI(title="API de Matemáticas")

# Configuramos CORS para permitir que React se comunique con Python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # En desarrollo permitimos todo
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Definimos cómo esperamos recibir los datos desde React
class MatrizRequest(BaseModel):
    matriz: List[List[float]]

class VectorRequest(BaseModel):
    vectorA: List[float]
    vectorB: List[float]
    operacion: str

def limpiar_numero(valor):
    """Convierte 1.0 a 1, pero deja 1.5 como 1.5"""
    if valor == int(valor):
        return int(valor)
    return round(valor, 4) # De paso, redondeamos a 4 decimales máximo para que no queden números larguísimos

@app.post("/determinante-2x2")
def calcular_determinante_2x2(datos: MatrizRequest):
    matriz_input = datos.matriz
    
    # Validación simple: asegurarnos de que sea 2x2
    if len(matriz_input) != 2 or len(matriz_input[0]) != 2 or len(matriz_input[1]) != 2:
        raise HTTPException(status_code=400, detail="La matriz debe ser exactamente de 2x2")
    
    a = matriz_input[0][0]
    b = matriz_input[0][1]
    c = matriz_input[1][0]
    d = matriz_input[1][1]
    
    # Creamos la matriz con SymPy
    M = sp.Matrix(matriz_input)
    
    # Calculamos el determinante
    determinante = M.det()
    
    # Operaciones para el paso a paso
    diagonal_principal = a * d
    diagonal_secundaria = b * c
    
    # Armamos la respuesta enriquecida con colores y flechas
    return {
        "metodo": "Determinante 2x2",
        "matriz_original": matriz_input,
        "resultado_final": float(determinante),
        "pasos": [
            {
                "explicacion": "Identificamos las diagonales en la matriz original:",
                # Usamos bmatrix para dibujar la matriz y coloreamos los números adentro
                "latex": f"\\begin{{bmatrix}} \\textcolor{{blue}}{{{a}}} & \\textcolor{{red}}{{{b}}} \\\\ \\textcolor{{red}}{{{c}}} & \\textcolor{{blue}}{{{d}}} \\end{{bmatrix}}"
            },
            {
                "explicacion": "1. Multiplicamos la diagonal principal (azul):",
                "latex": f"\\textcolor{{blue}}{{{a} \\cdot {d}}} \\xrightarrow{{\\text{{ obtenemos }}}} \\textcolor{{blue}}{{{diagonal_principal}}}"
            },
            {
                "explicacion": "2. Multiplicamos la diagonal secundaria (roja):",
                "latex": f"\\textcolor{{red}}{{{b} \\cdot {c}}} \\xrightarrow{{\\text{{ obtenemos }}}} \\textcolor{{red}}{{{diagonal_secundaria}}}"
            },
            {
                "explicacion": "3. Restamos el resultado rojo al resultado azul:",
                "latex": f"\\textcolor{{blue}}{{{diagonal_principal}}} - (\\textcolor{{red}}{{{diagonal_secundaria}}}) \\xrightarrow{{\\text{{ resultado final }}}} {determinante}"
            }
        ]
    }


@app.post("/determinante-3x3")
def calcular_determinante_3x3(datos: MatrizRequest):
    m = datos.matriz
    if len(m) != 3 or any(len(fila) != 3 for fila in m):
        raise HTTPException(status_code=400, detail="Debe ser una matriz 3x3")

    # LIMPIEZA MÁGICA: Pasamos toda la matriz por nuestra nueva función
    m = [[limpiar_numero(num) for num in fila] for fila in m]

    # Ahora a, b, c, etc., van a ser números enteros limpios (1, 5, -3)
    a, b, c = m[0][0], m[0][1], m[0][2]
    d, e, f = m[1][0], m[1][1], m[1][2]
    g, h, i = m[2][0], m[2][1], m[2][2]

    p1, p2, p3 = a * e * i, b * f * g, c * d * h
    s1, s2, s3 = c * e * g, a * f * h, b * d * i
    
    suma_p = p1 + p2 + p3
    suma_s = s1 + s2 + s3
    det = suma_p - suma_s

    # 1. Matriz original y ampliada en gris
    matriz_original = f"\\begin{{vmatrix}} {a} & {b} & {c} \\\\ {d} & {e} & {f} \\\\ {g} & {h} & {i} \\end{{vmatrix}}"
    matriz_ampliada = f"\\left| \\begin{{array}}{{ccc|cc}} {a} & {b} & {c} & \\textcolor{{gray}}{{{a}}} & \\textcolor{{gray}}{{{b}}} \\\\ {d} & {e} & {f} & \\textcolor{{gray}}{{{d}}} & \\textcolor{{gray}}{{{e}}} \\\\ {g} & {h} & {i} & \\textcolor{{gray}}{{{g}}} & \\textcolor{{gray}}{{{h}}} \\end{{array}} \\right|"

    # 2. Matriz iluminando las Diagonales Principales (Azul)
    matriz_azul = f"\\left| \\begin{{array}}{{ccc|cc}} \\textcolor{{blue}}{{{a}}} & \\textcolor{{blue}}{{{b}}} & \\textcolor{{blue}}{{{c}}} & \\textcolor{{gray}}{{{a}}} & \\textcolor{{gray}}{{{b}}} \\\\ {d} & \\textcolor{{blue}}{{{e}}} & \\textcolor{{blue}}{{{f}}} & \\textcolor{{blue}}{{{d}}} & \\textcolor{{gray}}{{{e}}} \\\\ {g} & {h} & \\textcolor{{blue}}{{{i}}} & \\textcolor{{blue}}{{{g}}} & \\textcolor{{blue}}{{{h}}} \\end{{array}} \\right|"

    # 3. Matriz iluminando las Diagonales Secundarias (Rojo)
    matriz_roja = f"\\left| \\begin{{array}}{{ccc|cc}} {a} & {b} & \\textcolor{{red}}{{{c}}} & \\textcolor{{red}}{{{a}}} & \\textcolor{{red}}{{{b}}} \\\\ {d} & \\textcolor{{red}}{{{e}}} & \\textcolor{{red}}{{{f}}} & \\textcolor{{red}}{{{d}}} & \\textcolor{{gray}}{{{e}}} \\\\ \\textcolor{{red}}{{{g}}} & \\textcolor{{red}}{{{h}}} & \\textcolor{{red}}{{{i}}} & \\textcolor{{gray}}{{{g}}} & \\textcolor{{gray}}{{{h}}} \\end{{array}} \\right|"

    return {
        "resultado_final": limpiar_numero(det),
        "pasos": [
            {
                "explicacion": "1. Para aplicar Sarrus, copiamos las dos primeras columnas a la derecha:",
                "latex": f"{matriz_original} \\xrightarrow{{\\text{{ ampliamos }}}} {matriz_ampliada}"
            },
            {
                "explicacion": "2. Multiplicamos las 3 diagonales principales (marcadas en azul) y sumamos:",
                # Ponemos la matriz azul, un salto de línea (\\\\), y la fórmula
                "latex": f"{matriz_azul} \\\\ \\textcolor{{blue}}{{({a} \\cdot {e} \\cdot {i}) + ({b} \\cdot {f} \\cdot {g}) + ({c} \\cdot {d} \\cdot {h}) = {suma_p}}}"
            },
            {
                "explicacion": "3. Multiplicamos las 3 diagonales secundarias (marcadas en rojo) y sumamos:",
                "latex": f"{matriz_roja} \\\\ \\textcolor{{red}}{{({c} \\cdot {e} \\cdot {g}) + ({a} \\cdot {f} \\cdot {h}) + ({b} \\cdot {d} \\cdot {i}) = {suma_s}}}"
            },
            {
                "explicacion": "4. Finalmente, restamos el resultado rojo al resultado azul:",
                "latex": f"\\textcolor{{blue}}{{{suma_p}}} - (\\textcolor{{red}}{{{suma_s}}}) = {det}"
            }
        ]
    }

@app.post("/gauss-3x3")
def resolver_gauss_3x3(datos: MatrizRequest):
    m = datos.matriz
    if len(m) != 3 or any(len(fila) != 4 for fila in m):
        raise HTTPException(status_code=400, detail="Debe ser una matriz ampliada 3x4")

    # 1. FRACCIONES EXACTAS: Convertimos toda la matriz a fracciones puras con SymPy
    M = sp.Matrix(m).applyfunc(sp.nsimplify)
    pasos = []

    pasos.append({"explicacion": "Planteamos la matriz ampliada inicial:", "latex": sp.latex(M)})

    # 2. FUNCIÓN RELATORA: Arma el string de LaTeX con el paso a paso de la fila
    def generar_detalle(f_dest, f_orig, factor):
        # Extraemos las filas antes de modificarlas
        row_dest = M.row(f_dest)
        row_orig = M.row(f_orig)
        nueva_fila = row_dest - factor * row_orig
        
        # Formateamos los números como vectores entre corchetes [a, b, c, d]
        str_dest = "\\left[ " + ", ".join([sp.latex(val) for val in row_dest]) + " \\right]"
        str_orig = "\\left[ " + ", ".join([sp.latex(val) for val in row_orig]) + " \\right]"
        str_nueva = "\\left[ " + ", ".join([sp.latex(val) for val in nueva_fila]) + " \\right]"
        
        factor_tex = sp.latex(factor)
        
        # Armamos las dos líneas de explicación matemática
        linea_formula = f"F_{f_dest+1} \\rightarrow F_{f_dest+1} - \\left({factor_tex}\\right) \\cdot F_{f_orig+1}"
        linea_numeros = f"{str_dest} - \\left({factor_tex}\\right) \\cdot {str_orig} = {str_nueva}"
        
        return f"{linea_formula} \\\\ {linea_numeros}"

    # Paso 1: Pivoteo robusto (buscar un número distinto de cero si el primero es cero)
    if M[0, 0] == 0:
        if M[1, 0] != 0:
            M.row_swap(0, 1)
            pasos.append({"explicacion": "Intercambiamos Fila 1 y Fila 2 para evitar un pivote en cero:", "latex": sp.latex(M)})
        elif M[2, 0] != 0:
            M.row_swap(0, 2)
            pasos.append({"explicacion": "Intercambiamos Fila 1 y Fila 3 para evitar un pivote en cero:", "latex": sp.latex(M)})

    # Operaciones para hacer ceros en la primera columna
    if M[0, 0] != 0:
        if M[1, 0] != 0:
            factor = M[1, 0] / M[0, 0]
            detalle = generar_detalle(1, 0, factor) # Generamos el texto detallado
            M[1, :] = M[1, :] - factor * M[0, :]    # Hacemos la matemática real
            pasos.append({
                "explicacion": "Hacemos cero la posición (2,1):", 
                "latex": f"{detalle} \\\\ \\\\ {sp.latex(M)}"
            })

        if M[2, 0] != 0:
            factor = M[2, 0] / M[0, 0]
            detalle = generar_detalle(2, 0, factor)
            M[2, :] = M[2, :] - factor * M[0, :]
            pasos.append({
                "explicacion": "Hacemos cero la posición (3,1):", 
                "latex": f"{detalle} \\\\ \\\\ {sp.latex(M)}"
            })

    # Paso 2: Hacer ceros en la segunda columna
    if M[1, 1] == 0 and M[2, 1] != 0:
        M.row_swap(1, 2)
        pasos.append({"explicacion": "Intercambiamos Fila 2 y Fila 3 porque el segundo pivote era cero:", "latex": sp.latex(M)})

    if M[1, 1] != 0 and M[2, 1] != 0:
        factor = M[2, 1] / M[1, 1]
        detalle = generar_detalle(2, 1, factor)
        M[2, :] = M[2, :] - factor * M[1, :]
        pasos.append({
            "explicacion": "Hacemos cero la posición (3,2):", 
            "latex": f"{detalle} \\\\ \\\\ {sp.latex(M)}"
        })

    # Paso 3: Despeje final (Sustitución hacia atrás con detalle)
    try:
        # Fila 3: c33*z = r3 -> z = r3/c33
        z_val = M[2, 3] / M[2, 2]
        desc_z = f"z = \\frac{{{sp.latex(M[2, 3])}}}{{{sp.latex(M[2, 2])}}} = {sp.latex(z_val)}"

        # Fila 2: c22*y + c23*z = r2 -> y = (r2 - c23*z) / c22
        y_val = (M[1, 3] - M[1, 2] * z_val) / M[1, 1]
        desc_y = f"y = \\frac{{{sp.latex(M[1, 3])} - ({sp.latex(M[1, 2])}) \\cdot ({sp.latex(z_val)})}}{{{sp.latex(M[1, 1])}}} = {sp.latex(y_val)}"

        # Fila 1: c11*x + c12*y + c13*z = r1 -> x = (r1 - c12*y - c13*z) / c11
        x_val = (M[0, 3] - M[0, 1] * y_val - M[0, 2] * z_val) / M[0, 0]
        desc_x = f"x = \\frac{{{sp.latex(M[0, 3])} - ({sp.latex(M[0, 1])}) \\cdot ({sp.latex(y_val)}) - ({sp.latex(M[0, 2])}) \\cdot ({sp.latex(z_val)})}}{{{sp.latex(M[0, 0])}}} = {sp.latex(x_val)}"

        # ¡Acá estaba el error! Ahora usamos la variable correcta: resultado_texto
        resultado_texto = f"x = {sp.latex(x_val)}, \\quad y = {sp.latex(y_val)}, \\quad z = {sp.latex(z_val)}"
        
        pasos.append({
            "explicacion": "4. Sustitución hacia atrás (Despeje de variables):",
            "latex": f"\\text{{De Fila 3: }} {desc_z} \\\\ \\text{{De Fila 2: }} {desc_y} \\\\ \\text{{De Fila 1: }} {desc_x}"
        })
        
    except Exception: # Cambiamos ZeroDivisionError por Exception para atajar cualquier falla matemática de SymPy
        resultado_texto = "El sistema no tiene solución única (es incompatible o indeterminado)."

    return {
        "resultado_final": resultado_texto,
        "pasos": pasos
    }

@app.post("/cramer-3x3")
def resolver_cramer_3x3(datos: MatrizRequest):
    m = datos.matriz
    if len(m) != 3 or any(len(fila) != 4 for fila in m):
        raise HTTPException(status_code=400, detail="Debe ser una matriz ampliada 3x4")

    # Separamos la matriz principal (A) de los resultados (B)
    A = sp.Matrix([fila[:3] for fila in m])
    B = sp.Matrix([fila[3] for fila in m])

    # 1. Calculamos el determinante principal (Delta)
    det_A = A.det()
    
    if det_A == 0:
        return {
            "resultado_final": "Sin solución única",
            "pasos": [{"explicacion": "El determinante principal es 0. La Regla de Cramer no se puede aplicar (el sistema no tiene solución o tiene infinitas).", "latex": "\\Delta = 0"}]
        }

    # 2. Reemplazamos columnas para calcular Delta X, Delta Y y Delta Z
    Ax = A.copy()
    Ax[:, 0] = B  # Reemplazamos la primera columna por los resultados
    det_Ax = Ax.det()

    Ay = A.copy()
    Ay[:, 1] = B  # Reemplazamos la segunda columna
    det_Ay = Ay.det()

    Az = A.copy()
    Az[:, 2] = B  # Reemplazamos la tercera columna
    det_Az = Az.det()

    # 3. Calculamos el valor final de las incógnitas
    x = det_Ax / det_A
    y = det_Ay / det_A
    z = det_Az / det_A

    return {
        "resultado_final": f"x = {x}, \\quad y = {y}, \\quad z = {z}",
        "pasos": [
            {
                "explicacion": "1. Calculamos el determinante principal (Δ) usando solo las columnas de x, y, z:",
                "latex": f"\\Delta = {det_A}"
            },
            {
                "explicacion": "2. Calculamos Δx (reemplazando la columna de 'x' por la columna de resultados):",
                "latex": f"\\Delta x = {det_Ax}"
            },
            {
                "explicacion": "3. Calculamos Δy (reemplazando la columna de 'y' por los resultados):",
                "latex": f"\\Delta y = {det_Ay}"
            },
            {
                "explicacion": "4. Calculamos Δz (reemplazando la columna de 'z' por los resultados):",
                "latex": f"\\Delta z = {det_Az}"
            },
            {
                "explicacion": "5. Finalmente, dividimos cada determinante parcial por el principal (Δ):",
                "latex": f"x = \\frac{{\\Delta x}}{{\\Delta}} = {x} \\\\ y = \\frac{{\\Delta y}}{{\\Delta}} = {y} \\\\ z = \\frac{{\\Delta z}}{{\\Delta}} = {z}"
            }
        ]
    }

@app.post("/vectores")
def calcular_vectores(datos: VectorRequest):
    vA = sp.Matrix(datos.vectorA)
    vB = sp.Matrix(datos.vectorB)
    op = datos.operacion
    
    pasos = []
    
    if op == "suma":
        res = vA + vB
        res_list = list(res)
        pasos.append({"explicacion": "Sumamos componente a componente (x con x, y con y, z con z):", "latex": f"({vA[0]} + {vB[0]}, \\quad {vA[1]} + {vB[1]}, \\quad {vA[2]} + {vB[2]})"})
        resultado_final = f"[{res_list[0]}, \\quad {res_list[1]}, \\quad {res_list[2]}]"
        
    elif op == "resta":
        res = vA - vB
        res_list = list(res)
        pasos.append({"explicacion": "Restamos componente a componente:", "latex": f"({vA[0]} - ({vB[0]}), \\quad {vA[1]} - ({vB[1]}), \\quad {vA[2]} - ({vB[2]}))"})
        resultado_final = f"[{res_list[0]}, \\quad {res_list[1]}, \\quad {res_list[2]}]"
        
    elif op == "escalar":
        # Producto escalar (dot product) devuelve un número, no un vector
        res = vA.dot(vB)
        pasos.append({"explicacion": "Multiplicamos componentes homólogas y sumamos los resultados:", "latex": f"({vA[0]} \\cdot {vB[0]}) + ({vA[1]} \\cdot {vB[1]}) + ({vA[2]} \\cdot {vB[2]})"})
        resultado_final = str(float(res))
        
    elif op == "vectorial":
        # Producto vectorial (cross product) devuelve un vector ortogonal
        res = vA.cross(vB)
        res_list = list(res)
        pasos.append({"explicacion": "Aplicamos el determinante para el producto cruz (i, j, k):", "latex": f"i({vA[1]}\\cdot{vB[2]} - {vA[2]}\\cdot{vB[1]}) - j({vA[0]}\\cdot{vB[2]} - {vA[2]}\\cdot{vB[0]}) + k({vA[0]}\\cdot{vB[1]} - {vA[1]}\\cdot{vB[0]})"})
        resultado_final = f"[{res_list[0]}, \\quad {res_list[1]}, \\quad {res_list[2]}]"
        
    else:
        raise HTTPException(status_code=400, detail="Operación no válida")

    return {
        "resultado_final": resultado_final,
        "pasos": pasos
    }