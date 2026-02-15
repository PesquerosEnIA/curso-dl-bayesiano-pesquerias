# ❓ Preguntas Frecuentes (FAQ)

> 🐟 **Pesqueros en IA** — Inteligencia Artificial para el Mar del Mañana

## Instalacion y Configuracion

### No puedo instalar PyTorch

**Problema:** Error al ejecutar `pip install torch`

**Solucion:**
1. Verifica tu version de Python: `python --version` (necesitas 3.9+)
2. Usa el comando especifico para tu sistema desde https://pytorch.org/get-started/locally/
3. Para CPU solamente:
```bash
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

### Jupyter no encuentra el kernel

**Problema:** El notebook no reconoce el entorno virtual

**Solucion:**
```bash
# Activa tu entorno virtual primero, luego:
pip install ipykernel
python -m ipykernel install --user --name=curso-dl --display-name="Curso DL Bayesiano"
```

### Error "Module not found"

**Problema:** `ModuleNotFoundError: No module named 'pgmpy'`

**Solucion:**
1. Asegurate de tener el entorno virtual activado
2. Reinstala las dependencias:
```bash
pip install -r requirements.txt
```

---

## Conceptos

### Cual es la diferencia entre MLP y BNN?

| Aspecto | MLP | BNN |
|---------|-----|-----|
| Pesos | Valores fijos | Distribuciones |
| Salida | Prediccion unica | Prediccion + incertidumbre |
| Interpretacion | "El modelo dice X" | "El modelo dice X con Y% de confianza" |
| Velocidad | Mas rapido | Mas lento (multiples pasadas) |

### Por que usar redes bayesianas en pesquerias?

Las redes bayesianas permiten:
1. **Modelar relaciones causales** - Entender que causa que
2. **Incorporar conocimiento experto** - Definir la estructura del grafo
3. **Manejar incertidumbre** - Razonar con informacion incompleta
4. **Hacer inferencia** - "Si la temperatura sube, que pasa con la sostenibilidad?"

### Que significa "incertidumbre epistemica"?

Es la incertidumbre por **falta de conocimiento**. Se puede reducir con mas datos. Ejemplo: Si el modelo nunca ha visto temperaturas mayores a 30C, tendra alta incertidumbre para esos casos.

Contrasta con **incertidumbre aleatoria** (inherente a los datos), que no se puede reducir.

---

## Problemas Comunes

### El modelo siempre predice la misma clase

**Posibles causas:**
1. **Desbalance de clases** - Una clase domina los datos
2. **Learning rate muy alto** - El modelo no converge
3. **Modelo muy simple** - No captura los patrones

**Soluciones:**
```python
# 1. Verificar balance
print(df['Sustainable'].value_counts())

# 2. Reducir learning rate
optimizer = torch.optim.Adam(model.parameters(), lr=0.0001)  # Reducir

# 3. Agregar capas
model = MLP(input_dim=10, hidden_dims=[64, 32, 16])  # Mas capas
```

### Overfitting: Train loss baja pero val loss sube

**Soluciones:**
1. **Agregar Dropout:**
```python
self.dropout = nn.Dropout(0.3)
```

2. **Early Stopping:**
```python
if val_loss > best_val_loss:
    patience_counter += 1
    if patience_counter >= 10:
        break
```

3. **Mas datos de entrenamiento**

### La red bayesiana tarda mucho en entrenar

**Soluciones:**
1. **Reducir el numero de estados:**
```python
# En lugar de 5 bins, usar 3
df_disc = discretizar_para_bayesiano(df, n_bins=3)
```

2. **Simplificar la estructura** - Menos aristas en el DAG

3. **Usar inferencia aproximada** en lugar de exacta

---

## Notebooks

### Como reiniciar un notebook desde cero?

En Jupyter:
- `Kernel` > `Restart & Clear Output`
- O `Kernel` > `Restart & Run All`

### El notebook se congela al entrenar

**Posibles causas:**
1. Batch size muy grande para tu RAM
2. Dataset demasiado grande

**Soluciones:**
```python
# Reducir batch size
train_loader = DataLoader(dataset, batch_size=16)  # En lugar de 64

# Usar subset de datos para pruebas
df_small = df.sample(n=200, random_state=42)
```

### Como guardar el progreso del modelo?

```python
# Guardar
torch.save(model.state_dict(), 'modelo_entrenado.pth')

# Cargar
model = MLP(input_dim=10, hidden_dims=[64, 32])
model.load_state_dict(torch.load('modelo_entrenado.pth'))
```

---

## Datos

### Puedo usar mis propios datos?

Si, adapta la funcion de carga:

```python
import pandas as pd

# Cargar tu CSV
df = pd.read_csv('mis_datos.csv')

# Asegurar que tiene las columnas necesarias
columnas_requeridas = ['SST_C', 'Fleet_Size', 'Sustainable', ...]
assert all(col in df.columns for col in columnas_requeridas)
```

### Mis datos tienen valores faltantes

```python
# Opcion 1: Eliminar filas con nulos
df_clean = df.dropna()

# Opcion 2: Rellenar con la media
df['columna'] = df['columna'].fillna(df['columna'].mean())

# Opcion 3: Interpolar
df['columna'] = df['columna'].interpolate()
```

### Como normalizar los datos?

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Para nuevos datos:
X_new_scaled = scaler.transform(X_new)
```

---

## Evaluacion

### Que metrica debo usar?

| Situacion | Metrica Recomendada |
|-----------|---------------------|
| Clases balanceadas | Accuracy |
| Clases desbalanceadas | F1-Score, AUC-ROC |
| Falsos negativos son costosos | Recall |
| Falsos positivos son costosos | Precision |
| Necesito un umbral optimo | AUC-ROC |

### Como interpretar la matriz de confusion?

```
                 Predicho
              Neg    Pos
Actual  Neg   TN     FP
        Pos   FN     TP

TN = Verdaderos Negativos (correcto)
TP = Verdaderos Positivos (correcto)
FN = Falsos Negativos (error tipo II)
FP = Falsos Positivos (error tipo I)
```

---

## Proyecto Final

### Cuanto codigo debo escribir?

El proyecto debe demostrar que entendiste los conceptos. No necesitas codigo desde cero - puedes reutilizar funciones del curso. Lo importante es:

1. **Justificar decisiones** - Por que elegiste ese modelo?
2. **Analizar resultados** - Que significa la incertidumbre?
3. **Proponer mejoras** - Que harias con mas tiempo?

### Puedo trabajar en grupo?

Consulta con tu instructor. Si se permite:
- Documenta quien hizo que
- Cada persona debe entender todo el codigo
- Las presentaciones son individuales

---

## Contacto y Ayuda

### Donde puedo hacer preguntas?

1. **GitHub Issues:** https://github.com/PesquerosEnIA/curso-dl-bayesiano-pesquerias/issues
2. **Comunidad Pesqueros en IA:** Canales de Discord/Slack (si disponibles)

### Encontre un error en el curso

Abre un Issue en GitHub con:
- Notebook y celda donde ocurre
- Mensaje de error completo
- Tu version de Python y librerias (`pip freeze`)

---

*Última actualización: Febrero 2026*

---

Hecho con 🐟 por la comunidad **Pesqueros en IA**  
Desarrollado por [Ariel Luján Giamportone](https://www.linkedin.com/in/agiamportone/)
