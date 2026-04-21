import { useState } from 'react';
import 'katex/dist/katex.min.css';
import Latex from 'react-latex-next';
import './App.css'; 

function App() {
  const [tabActiva, setTabActiva] = useState('2x2');
  
  // Estados de Matrices
  const [matriz2x2, setMatriz2x2] = useState([[0, 0], [0, 0]]);
  const [matriz3x3, setMatriz3x3] = useState([[0, 0, 0], [0, 0, 0], [0, 0, 0]]);
  const [matrizGauss, setMatrizGauss] = useState([[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]);
  const [matrizCramer, setMatrizCramer] = useState([[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]);
  
  // Nuevos Estados para Vectores
  const [vectorA, setVectorA] = useState([0, 0, 0]);
  const [vectorB, setVectorB] = useState([0, 0, 0]);
  const [operacionVector, setOperacionVector] = useState('suma');

  const [resultado, setResultado] = useState(null);
  const [error, setError] = useState("");

  // Funciones de actualización
  const actualizarMatriz = (matriz, setMatriz, fila, col, valor) => {
    const nueva = [...matriz.map(row => [...row])];
    nueva[fila][col] = Number(valor);
    setMatriz(nueva);
  };

  const actualizarVector = (vector, setVector, index, valor) => {
    const nuevo = [...vector];
    nuevo[index] = Number(valor);
    setVector(nuevo);
  };

  const cambiarTab = (tab) => {
    setTabActiva(tab);
    setResultado(null);
    setError("");
  };

  const limpiarCalculadora = () => {
    if (tabActiva === '2x2') setMatriz2x2([[0, 0], [0, 0]]);
    else if (tabActiva === '3x3') setMatriz3x3([[0, 0, 0], [0, 0, 0], [0, 0, 0]]);
    else if (tabActiva === 'gauss') setMatrizGauss([[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]);
    else if (tabActiva === 'cramer') setMatrizCramer([[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]);
    else {
      setVectorA([0, 0, 0]);
      setVectorB([0, 0, 0]);
    }
    setResultado(null);
    setError("");
  };

  const calcularOperacion = async () => {
    setError("");
    setResultado(null);
    
    let endpoint = "";
    let payload = {}; // El paquete de datos que vamos a enviar

    if (tabActiva === '2x2') { endpoint = 'determinante-2x2'; payload = { matriz: matriz2x2 }; } 
    else if (tabActiva === '3x3') { endpoint = 'determinante-3x3'; payload = { matriz: matriz3x3 }; } 
    else if (tabActiva === 'gauss') { endpoint = 'gauss-3x3'; payload = { matriz: matrizGauss }; }
    else if (tabActiva === 'cramer') { endpoint = 'cramer-3x3'; payload = { matriz: matrizCramer }; }
    else if (tabActiva === 'vectores') { endpoint = 'vectores'; payload = { vectorA: vectorA, vectorB: vectorB, operacion: operacionVector }; }

    try {
      const response = await fetch(`http://127.0.0.1:8000/${endpoint}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload), // Enviamos el payload dinámico
      });

      if (!response.ok) throw new Error("Error en el cálculo. Verifica los datos.");
      const data = await response.json();
      setResultado(data);
    } catch (err) {
      setError(err.message || "Hubo un problema al conectar con el servidor.");
    }
  };

  const renderGrid3x4 = (matrizEstado, funcionSetState) => (
    <div>
      {/* Cabecera para guiar al usuario */}
      <div style={{ display: 'grid', gridTemplateColumns: '60px 60px 60px 20px 60px', gap: '15px', textAlign: 'center', fontWeight: 'bold', color: '#007BFF', marginBottom: '10px' }}>
        <span>X</span><span>Y</span><span>Z</span><span></span><span>=</span>
      </div>
      
      {/* La grilla que ya tenías */}
      <div className="matriz-grid cuatro">
        {[0, 1, 2].map((fila) => (
          <div key={`fila-${fila}`} style={{ display: 'contents' }}>
            <input className="matriz-input" type="number" value={matrizEstado[fila][0]} onChange={(e) => actualizarMatriz(matrizEstado, funcionSetState, fila, 0, e.target.value)} />
            <input className="matriz-input" type="number" value={matrizEstado[fila][1]} onChange={(e) => actualizarMatriz(matrizEstado, funcionSetState, fila, 1, e.target.value)} />
            <input className="matriz-input" type="number" value={matrizEstado[fila][2]} onChange={(e) => actualizarMatriz(matrizEstado, funcionSetState, fila, 2, e.target.value)} />
            <div className="linea-divisoria"></div>
            <input className="matriz-input" type="number" style={{backgroundColor: '#eaf4fc'}} value={matrizEstado[fila][3]} onChange={(e) => actualizarMatriz(matrizEstado, funcionSetState, fila, 3, e.target.value)} />
          </div>
        ))}
      </div>
    </div>
  );

  // Diccionario con la teoría estática para cada tema
  const teoriaGeneral = {
    '2x2': {
      titulo: "💡 ¿Qué estamos haciendo?",
      texto: "El determinante de una matriz 2x2 se calcula multiplicando los elementos de la diagonal principal (azul) y restándole el producto de la diagonal secundaria (rojo). En geometría, este número representa el área del paralelogramo formado por los dos vectores de la matriz."
    },
    '3x3': {
      titulo: "💡 La Regla de Sarrus",
      texto: "Sarrus es un truco visual para matrices 3x3. Consiste en sumar los productos de las tres diagonales principales (azules) y restar los productos de las tres diagonales secundarias (rojas). En la vida real, este valor representa el volumen de la figura 3D que forman los tres vectores."
    },
    'gauss': {
      titulo: "💡 El Método de Eliminación",
      texto: "El objetivo de Gauss es transformar un sistema complejo en uno 'escalonado' haciendo operaciones válidas entre sus filas. Al lograr que haya ceros en la esquina inferior izquierda, podemos despejar fácilmente la última variable (z) y luego ir subiendo para encontrar el resto (y, x)."
    },
    'cramer': {
      titulo: "💡 La Lógica de Cramer",
      texto: "Cramer usa determinantes para aislar cada variable. La regla dice que cada incógnita es una fracción: abajo va el determinante original del sistema (Δ), y arriba va el determinante del sistema pero reemplazando la columna de esa variable por la columna de los resultados."
    },
    'vectores': {
      titulo: "💡 Operaciones Vectoriales",
      texto: "La suma y resta se calculan alineando los vectores (x con x, y con y, z con z). El Producto Escalar devuelve un solo número que indica qué tan 'alineados' están los vectores. El Producto Vectorial devuelve un tercer vector completamente nuevo que apunta en un ángulo de 90 grados respecto a los dos originales."
    }
  };

  return (
    <div className="calculadora-container">
      <h2 style={{ color: '#2c3e50', marginBottom: '30px' }}>Calculadora de Álgebra Lineal</h2>
      
      {/* Botones de Navegación */}
      <nav className="tabs-nav" style={{ flexWrap: 'wrap' }}>
        <button className={`tab-btn ${tabActiva === '2x2' ? 'active' : ''}`} onClick={() => cambiarTab('2x2')}>Determinante 2x2</button>
        <button className={`tab-btn ${tabActiva === '3x3' ? 'active' : ''}`} onClick={() => cambiarTab('3x3')}>Determinante 3x3</button>
        <button className={`tab-btn ${tabActiva === 'gauss' ? 'active' : ''}`} onClick={() => cambiarTab('gauss')}>Sistema (Gauss)</button>
        <button className={`tab-btn ${tabActiva === 'cramer' ? 'active' : ''}`} onClick={() => cambiarTab('cramer')}>Sistema (Cramer)</button>
        <button className={`tab-btn ${tabActiva === 'vectores' ? 'active' : ''}`} onClick={() => cambiarTab('vectores')}>Operaciones con Vectores</button>
      </nav>

      {/* Renderizado Condicional */}
      <div className="matriz-wrapper">
        <div className={tabActiva !== 'vectores' ? "matriz-corchetes" : ""}>
          {tabActiva === '2x2' && (
            <div className="matriz-grid dos">
               {[0, 1].map(f => [0, 1].map(c => <input key={`${f}-${c}`} className="matriz-input" type="number" value={matriz2x2[f][c]} onChange={(e) => actualizarMatriz(matriz2x2, setMatriz2x2, f, c, e.target.value)} />))}
            </div>
          )}
          {tabActiva === '3x3' && (
            <div className="matriz-grid tres">
               {[0, 1, 2].map(f => [0, 1, 2].map(c => <input key={`${f}-${c}`} className="matriz-input" type="number" value={matriz3x3[f][c]} onChange={(e) => actualizarMatriz(matriz3x3, setMatriz3x3, f, c, e.target.value)} />))}
            </div>
          )}
          {tabActiva === 'gauss' && renderGrid3x4(matrizGauss, setMatrizGauss)}
          {tabActiva === 'cramer' && renderGrid3x4(matrizCramer, setMatrizCramer)}
          
          {/* Nueva Interfaz para Vectores */}
          {tabActiva === 'vectores' && (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '20px', width: '100%' }}>
              
              <div style={{ display: 'flex', alignItems: 'center', gap: '15px' }}>
                <strong style={{ width: '80px', color: '#2c3e50' }}>Vector A:</strong>
                <div className="matriz-corchetes" style={{ padding: '10px 15px' }}>
                  <div className="matriz-grid tres" style={{ gap: '10px' }}>
                    {[0, 1, 2].map(i => <input key={`vA-${i}`} className="matriz-input" style={{height: '50px'}} type="number" value={vectorA[i]} onChange={(e) => actualizarVector(vectorA, setVectorA, i, e.target.value)} />)}
                  </div>
                </div>
              </div>

              <div style={{ display: 'flex', alignItems: 'center', gap: '15px' }}>
                <strong style={{ width: '80px', color: '#2c3e50' }}>Vector B:</strong>
                <div className="matriz-corchetes" style={{ padding: '10px 15px' }}>
                  <div className="matriz-grid tres" style={{ gap: '10px' }}>
                    {[0, 1, 2].map(i => <input key={`vB-${i}`} className="matriz-input" style={{height: '50px'}} type="number" value={vectorB[i]} onChange={(e) => actualizarVector(vectorB, setVectorB, i, e.target.value)} />)}
                  </div>
                </div>
              </div>

              <div style={{ display: 'flex', alignItems: 'center', gap: '15px', marginTop: '10px' }}>
                <strong style={{ width: '80px', color: '#2c3e50' }}>Operación:</strong>
                <select 
                  value={operacionVector} 
                  onChange={(e) => setOperacionVector(e.target.value)}
                  style={{ padding: '12px', fontSize: '16px', borderRadius: '6px', border: '1px solid #ced4da', width: '250px' }}
                >
                  <option value="suma">Suma (A + B)</option>
                  <option value="resta">Resta (A - B)</option>
                  <option value="escalar">Producto Escalar (A · B)</option>
                  <option value="vectorial">Producto Vectorial (A × B)</option>
                </select>
              </div>

            </div>
          )}
        </div>
      </div>

      <div className="botones-accion" style={{ marginTop: '30px' }}>
        <button className="btn-calcular" onClick={calcularOperacion}>Calcular y mostrar paso a paso</button>
        <button className="btn-limpiar" onClick={limpiarCalculadora}>Limpiar</button>
      </div>

      {error && <p style={{ color: '#dc3545', marginTop: '15px' }}>{error}</p>}

      {/* Sección de Resultados */}
      {resultado && (
        <div style={{ marginTop: '30px', padding: '25px', backgroundColor: '#f8f9fa', borderRadius: '8px', borderLeft: '4px solid #007BFF' }}>
          <h3 style={{ marginTop: 0, color: '#2c3e50' }}>Resultado Final:</h3>
          <div className="latex-resultado">
            <Latex>{`$${resultado.resultado_final}$`}</Latex>
          </div>
          
          <hr style={{ borderColor: '#e9ecef', margin: '20px 0' }} />
          
          <h4 style={{ color: '#495057' }}>Resolución paso a paso:</h4>
          <div className="paso-a-paso-container">
            {resultado.pasos.map((paso, index) => (
              <div key={index} className="paso-item">
                <p className="paso-explicacion">Paso {index + 1}: {paso.explicacion}</p>
                <div className="paso-formula">
                  <Latex>{`$$${paso.latex}$$`}</Latex>
                </div>
              </div>
            ))}
          </div>

          {/* NUEVA CAJA DE TEORÍA */}
          <div style={{ 
            marginTop: '30px', 
            padding: '20px', 
            backgroundColor: '#eaf4fc', 
            borderRadius: '8px',
            border: '1px solid #b8daff',
            color: '#004085'
          }}>
            <h4 style={{ margin: '0 0 10px 0' }}>{teoriaGeneral[tabActiva].titulo}</h4>
            <p style={{ margin: 0, lineHeight: '1.6' }}>
              {teoriaGeneral[tabActiva].texto}
            </p>
          </div>

        </div>
      )}
    </div>
  );
}

export default App;