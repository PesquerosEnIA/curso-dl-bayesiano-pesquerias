# Curso: Deep Learning y Redes Bayesianas para Sostenibilidad Pesquera

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-En%20Desarrollo-yellow.svg)

Bienvenido al curso de la comunidad **Pesqueros en IA**.

Este curso te ensenara a aplicar tecnicas de Machine Learning modernas para predecir la sostenibilidad de operaciones pesqueras, incluyendo **Redes Bayesianas** para modelado causal y **Redes Neuronales Bayesianas (BNN)** para cuantificar incertidumbre en las predicciones.

---

## Objetivos del Curso

Al finalizar este curso, seras capaz de:

1. **Analizar datos pesqueros** con Python (Pandas, NumPy, Matplotlib)
2. **Construir redes bayesianas** para entender relaciones causales entre variables
3. **Implementar redes neuronales** con PyTorch para clasificacion
4. **Cuantificar incertidumbre** usando Redes Neuronales Bayesianas (BNN)
5. **Evaluar modelos** con metricas apropiadas (accuracy, precision, recall, AUC)
6. **Interpretar resultados** para toma de decisiones en gestion pesquera

---

## Estructura del Curso

| Modulo | Tema | Duracion | Nivel |
|--------|------|----------|-------|
| 1 | Introduccion | 1 semana | Basico |
| 2 | Analisis Exploratorio de Datos | 1 semana | Basico |
| 3 | Redes Bayesianas | 2 semanas | Intermedio |
| 4 | Deep Learning Basico | 2 semanas | Intermedio |
| 5 | Redes Neuronales Bayesianas | 2 semanas | Avanzado |
| 6 | Proyecto Final | 2 semanas | Avanzado |

**Duracion total:** 10 semanas (2-3 horas por semana)

---

## Contenido por Modulo

### Modulo 1: Introduccion
- Bienvenida y objetivos del curso
- Repaso de Python para ciencia de datos
- Introduccion a datos pesqueros y sostenibilidad

### Modulo 2: Analisis Exploratorio de Datos (EDA)
- Carga y limpieza de datos
- Visualizacion de datos pesqueros
- Estadistica descriptiva y correlaciones

### Modulo 3: Redes Bayesianas
- Fundamentos de probabilidad y teorema de Bayes
- Grafos Aciclicos Dirigidos (DAG)
- Inferencia bayesiana con pgmpy
- Aplicacion: Red de sostenibilidad pesquera

### Modulo 4: Deep Learning Basico
- Introduccion a redes neuronales
- PyTorch: tensores, autograd, nn.Module
- Clasificacion de sostenibilidad con MLP
- Evaluacion de modelos

### Modulo 5: Redes Neuronales Bayesianas (BNN)
- Por que importa la incertidumbre en ML
- Teoria de BNN y MC Dropout
- Implementacion de BNN con PyTorch
- Interpretacion de intervalos de confianza

### Modulo 6: Proyecto Final
- Proyecto integrador completo
- Predecir sostenibilidad de una nueva region pesquera

---

## Prerequisitos

### Conocimientos necesarios:
- **Python basico:** variables, funciones, loops, listas, diccionarios
- **Algebra lineal basica:** vectores, matrices (conceptos)
- **Estadistica descriptiva:** media, mediana, desviacion estandar

### No necesitas saber:
- Machine Learning previo
- Deep Learning
- Redes Bayesianas

---

## Instalacion

### 1. Clonar el repositorio

```bash
git clone https://github.com/PesquerosEnIA/curso-dl-bayesiano-pesquerias.git
cd curso-dl-bayesiano-pesquerias
```

### 2. Crear entorno virtual

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Iniciar Jupyter

```bash
jupyter notebook
```

---

## Como usar este curso

### Recomendaciones:

1. **Sigue el orden de los modulos** - Cada modulo construye sobre el anterior
2. **Ejecuta todo el codigo** - No solo leas, experimenta modificando valores
3. **Completa los ejercicios** - Estan en la carpeta `ejercicios/`
4. **Toma notas** - Agrega celdas markdown con tus observaciones
5. **Pregunta en la comunidad** - Usa los issues de GitHub o el canal de Discord

### Estructura de cada notebook:

```
1. Objetivos de aprendizaje
2. Conceptos teoricos (con ejemplos)
3. Codigo paso a paso
4. Ejercicios practicos
5. Resumen y proximos pasos
```

---

## Datos utilizados

Este curso utiliza **datos sinteticos** basados en patrones reales de la industria pesquera. No necesitas descargar datos externos.

### Variables principales:

| Variable | Descripcion | Unidad |
|----------|-------------|--------|
| SST_C | Temperatura superficial del mar | Celsius |
| Salinity_ppt | Salinidad | Partes por mil |
| Chlorophyll_mg_m3 | Clorofila-a | mg/m3 |
| Fleet_Size | Tamano de la flota | Embarcaciones |
| Fishing_Effort_hours | Esfuerzo pesquero | Horas |
| CPUE | Captura por unidad de esfuerzo | ton/hora |
| Sustainable | Variable objetivo (0/1) | Binaria |

---

## Recursos adicionales

- `recursos/glosario.md` - Definiciones de terminos tecnicos
- `recursos/bibliografia.md` - Referencias y lecturas recomendadas
- `recursos/faq.md` - Preguntas frecuentes

---

## Contribuir

Este curso es de codigo abierto. Si encuentras errores o quieres mejorar el contenido:

1. Abre un **Issue** describiendo el problema o mejora
2. Haz un **Fork** del repositorio
3. Crea una **rama** con tus cambios
4. Envia un **Pull Request**

---

## Licencia

Este proyecto esta bajo la licencia MIT. Ver `LICENSE` para mas detalles.

---

## Creditos

- **Comunidad:** [Pesqueros en IA](https://github.com/PesquerosEnIA)
- **Autor:** Ariel Giamportone
- **Basado en:** Proyecto [fisheries-sustainability-mlops](https://github.com/arielgiamportone/fisheries-sustainability-mlops)

---

## Contacto

- **GitHub:** https://github.com/PesquerosEnIA
- **Issues:** https://github.com/PesquerosEnIA/curso-dl-bayesiano-pesquerias/issues

---

*Hecho con carino para la comunidad pesquera hispanohablante.*
