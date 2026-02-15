# 📖 Glosario de Términos

> 🐟 **Pesqueros en IA** — Inteligencia Artificial para el Mar del Mañana

## A

### Accuracy (Exactitud)
Proporcion de predicciones correctas sobre el total de predicciones. Formula: (VP + VN) / (VP + VN + FP + FN).

### Activacion (Funcion de)
Funcion matematica aplicada a la salida de una neurona. Ejemplos: ReLU, Sigmoid, Tanh.

### AUC-ROC
Area Under the Receiver Operating Characteristic Curve. Metrica que mide la capacidad del modelo para distinguir entre clases.

### Autograd
Sistema de diferenciacion automatica en PyTorch para calcular gradientes.

## B

### Backpropagation
Algoritmo para calcular gradientes en redes neuronales, propagando el error desde la salida hacia las capas anteriores.

### Batch
Subconjunto de datos de entrenamiento procesado en una iteracion.

### Batch Size
Numero de muestras en un batch.

### BNN (Bayesian Neural Network)
Red Neuronal Bayesiana. Red neuronal que modela incertidumbre en sus pesos, permitiendo cuantificar la confianza en las predicciones.

## C

### Clasificacion
Tarea de ML donde la salida es una categoria discreta (ej: sostenible/no sostenible).

### Confusion Matrix (Matriz de Confusion)
Tabla que muestra verdaderos positivos, falsos positivos, verdaderos negativos y falsos negativos.

### CPD (Conditional Probability Distribution)
Distribucion de Probabilidad Condicional. En redes bayesianas, especifica P(X|Padres(X)).

### CPUE (Catch Per Unit Effort)
Captura por Unidad de Esfuerzo. Indicador clave de productividad pesquera.

### Cross-Validation
Tecnica de validacion que divide los datos en K pliegues, entrenando K veces usando diferentes combinaciones.

## D

### DAG (Directed Acyclic Graph)
Grafo Aciclico Dirigido. Estructura fundamental de las redes bayesianas.

### DataLoader
Clase de PyTorch que itera sobre un dataset en batches.

### Dropout
Tecnica de regularizacion que desactiva aleatoriamente neuronas durante el entrenamiento.

### d-separation
Criterio en DAGs para determinar independencia condicional entre variables.

## E

### Early Stopping
Tecnica para detener el entrenamiento cuando el rendimiento en validacion deja de mejorar.

### Epoch (Epoca)
Una pasada completa por todo el conjunto de entrenamiento.

### Epistemic Uncertainty (Incertidumbre Epistemica)
Incertidumbre debido a falta de conocimiento o datos. Puede reducirse con mas datos.

## F

### Feature (Caracteristica)
Variable de entrada a un modelo de ML.

### F1-Score
Media armonica de precision y recall. Formula: 2 * (Precision * Recall) / (Precision + Recall).

### Forward Pass
Propagacion de datos desde la entrada hasta la salida de la red.

## G

### Gradient Descent
Algoritmo de optimizacion que ajusta parametros en la direccion opuesta al gradiente.

### GPU
Graphics Processing Unit. Procesador especializado para calculos paralelos, util en deep learning.

## H

### Hidden Layer (Capa Oculta)
Capa de neuronas entre la entrada y la salida de una red neuronal.

### Hyperparameter
Parametro configurado antes del entrenamiento (ej: learning rate, numero de capas).

## I

### Inference (Inferencia)
Proceso de hacer predicciones con un modelo entrenado.

### Inferencia Bayesiana
Metodo para actualizar probabilidades basado en nuevas evidencias usando el teorema de Bayes.

## L

### Learning Rate
Tasa de aprendizaje. Controla el tamano de los pasos en gradient descent.

### Loss Function (Funcion de Perdida)
Funcion que mide el error entre predicciones y valores reales.

## M

### Markov Blanket
Conjunto de nodos que hacen a un nodo condicionalmente independiente del resto del grafo.

### MC Dropout (Monte Carlo Dropout)
Tecnica para estimar incertidumbre ejecutando multiples pasadas con dropout activo.

### MLP (Multilayer Perceptron)
Perceptron Multicapa. Red neuronal con una o mas capas ocultas.

## N

### nn.Module
Clase base en PyTorch para definir modelos de redes neuronales.

## O

### Overfitting (Sobreajuste)
Cuando un modelo memoriza los datos de entrenamiento y no generaliza bien.

### Optimizer
Algoritmo que actualiza los pesos de la red (ej: Adam, SGD).

## P

### pgmpy
Libreria de Python para redes bayesianas y modelos graficos probabilisticos.

### Precision
Proporcion de predicciones positivas que son correctas. Formula: VP / (VP + FP).

### Prior (A Priori)
Probabilidad inicial antes de observar evidencia.

### Posterior (A Posteriori)
Probabilidad actualizada despues de observar evidencia.

### PyTorch
Framework de deep learning desarrollado por Facebook/Meta.

## R

### Recall (Sensibilidad)
Proporcion de positivos reales que fueron correctamente identificados. Formula: VP / (VP + FN).

### Regularization
Tecnicas para prevenir overfitting (ej: L1, L2, Dropout).

### ReLU
Rectified Linear Unit. Funcion de activacion: max(0, x).

## S

### Sigmoid
Funcion de activacion que mapea valores al rango [0, 1]. Formula: 1 / (1 + e^(-x)).

### Softmax
Funcion que convierte un vector de valores en probabilidades que suman 1.

### SST (Sea Surface Temperature)
Temperatura Superficial del Mar. Variable oceanografica importante.

### Stochastic Gradient Descent (SGD)
Variante de gradient descent que usa muestras aleatorias.

## T

### Tensor
Estructura de datos multidimensional fundamental en PyTorch.

### Test Set
Conjunto de datos usado para evaluar el modelo final.

### Training Set
Conjunto de datos usado para entrenar el modelo.

## U

### Uncertainty Quantification
Cuantificacion de incertidumbre. Proceso de estimar la confianza en las predicciones.

### Underfitting (Subajuste)
Cuando un modelo es demasiado simple para capturar los patrones en los datos.

## V

### Validation Set
Conjunto de datos usado para ajustar hiperparametros.

### Variable Elimination
Algoritmo para inferencia exacta en redes bayesianas.

### Variational Inference
Metodo aproximado para inferencia bayesiana.

## W

### Weight (Peso)
Parametro aprendible en una red neuronal.

---

## Acronimos Comunes

| Acronimo | Significado |
|----------|-------------|
| AUC | Area Under Curve |
| BNN | Bayesian Neural Network |
| CNN | Convolutional Neural Network |
| CPD | Conditional Probability Distribution |
| CPUE | Catch Per Unit Effort |
| DAG | Directed Acyclic Graph |
| DL | Deep Learning |
| EDA | Exploratory Data Analysis |
| FN | False Negative |
| FP | False Positive |
| GPU | Graphics Processing Unit |
| MC | Monte Carlo |
| ML | Machine Learning |
| MLP | Multilayer Perceptron |
| ROC | Receiver Operating Characteristic |
| SGD | Stochastic Gradient Descent |
| SST | Sea Surface Temperature |
| TN | True Negative |
| TP | True Positive |
| VAE | Variational Autoencoder |
