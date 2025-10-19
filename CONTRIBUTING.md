# 🤝 Contribuyendo a Easy-DictGenerator

¡Gracias por tu interés en contribuir a Easy-DictGenerator! Este documento proporciona directrices para contribuir al proyecto.

## 📋 Tabla de Contenidos

- [Código de Conducta](#código-de-conducta)
- [¿Cómo Puedo Contribuir?](#cómo-puedo-contribuir)
- [Reportar Bugs](#reportar-bugs)
- [Sugerir Mejoras](#sugerir-mejoras)
- [Tu Primera Contribución](#tu-primera-contribución)
- [Proceso de Pull Request](#proceso-de-pull-request)
- [Guía de Estilo](#guía-de-estilo)
- [Estructura del Proyecto](#estructura-del-proyecto)

## 📜 Código de Conducta

Este proyecto se adhiere a un código de conducta. Al participar, se espera que mantengas este código. Por favor reporta comportamientos inaceptables a través de los issues del proyecto.

### Nuestros Estándares

- Uso de lenguaje acogedor e inclusivo
- Respeto a diferentes puntos de vista y experiencias
- Aceptación de críticas constructivas
- Enfoque en lo mejor para la comunidad
- Empatía hacia otros miembros de la comunidad

## 🤔 ¿Cómo Puedo Contribuir?

### Reportar Bugs

Los bugs se rastrean como [GitHub issues](https://github.com/dvchinx/Easy-DictGenerator/issues). Antes de crear un issue:

1. **Verifica** que el bug no haya sido reportado anteriormente
2. **Determina** qué repositorio es el responsable del problema
3. **Recopila** la información necesaria sobre el bug

**Para reportar un bug:**

- Usa un título claro y descriptivo
- Describe los pasos exactos para reproducir el problema
- Proporciona ejemplos específicos (comandos, archivos de salida, etc.)
- Describe el comportamiento observado y el comportamiento esperado
- Incluye screenshots si es posible
- Proporciona información sobre tu entorno:
  - Versión de Python
  - Sistema operativo
  - Versión del generador

### Sugerir Mejoras

Las sugerencias de mejoras también se rastrean como [GitHub issues](https://github.com/dvchinx/Easy-DictGenerator/issues).

**Para sugerir una mejora:**

- Usa un título claro y descriptivo
- Proporciona una descripción detallada de la mejora sugerida
- Explica por qué esta mejora sería útil
- Lista ejemplos de cómo funcionaría la mejora
- Menciona si estás dispuesto a implementarla

### Tu Primera Contribución

¿No estás seguro por dónde empezar? Busca issues etiquetados como:

- `good first issue` - Issues apropiados para principiantes
- `help wanted` - Issues que necesitan ayuda de la comunidad
- `bug` - Problemas confirmados que necesitan solución
- `enhancement` - Nuevas características o mejoras

## 🔄 Proceso de Pull Request

1. **Fork** el repositorio y crea tu rama desde `main`
2. **Implementa** tus cambios siguiendo la guía de estilo
3. **Asegúrate** de que tu código funciona correctamente
4. **Actualiza** la documentación si es necesario
5. **Escribe** mensajes de commit claros y descriptivos
6. **Abre** un Pull Request con una descripción completa

### Pasos Detallados

#### 1. Fork y Configuración

```bash
# Fork el repositorio en GitHub, luego:
git clone https://github.com/TU_USUARIO/Easy-DictGenerator.git
cd Easy-DictGenerator
git remote add upstream https://github.com/dvchinx/Easy-DictGenerator.git
```

#### 2. Crear una Rama

```bash
# Actualiza tu main
git checkout main
git pull upstream main

# Crea una nueva rama para tu feature/fix
git checkout -b feature/nombre-descriptivo
# o
git checkout -b fix/descripcion-del-bug
```

#### 3. Hacer Cambios

- Escribe código limpio y comentado
- Sigue las convenciones de Python (PEP 8)
- Asegúrate de que tu código funciona con Python 3.6+

#### 4. Commit de Cambios

```bash
git add .
git commit -m "Tipo: Descripción breve

Descripción más detallada de los cambios realizados.
Explica el por qué, no solo el qué."
```

**Tipos de commit:**
- `feat:` Nueva característica
- `fix:` Corrección de bug
- `docs:` Cambios en documentación
- `style:` Cambios de formato (no afectan el código)
- `refactor:` Refactorización de código
- `test:` Agregar o modificar tests
- `chore:` Cambios en el build o herramientas auxiliares

#### 5. Push y Pull Request

```bash
git push origin feature/nombre-descriptivo
```

Luego ve a GitHub y crea un Pull Request con:
- Título descriptivo
- Descripción detallada de los cambios
- Referencias a issues relacionados (#numero)
- Screenshots si aplica

## 🎨 Guía de Estilo

### Código Python

Seguimos [PEP 8](https://www.python.org/dev/peps/pep-0008/) con algunas excepciones:

```python
# ✅ Bueno
def generate_combinations(names, dates, documents):
    """
    Genera combinaciones entre diferentes tipos de datos.
    
    Args:
        names (list): Lista de nombres
        dates (list): Lista de fechas
        documents (list): Lista de documentos
        
    Returns:
        set: Conjunto de combinaciones generadas
    """
    combinations = set()
    
    for name in names:
        for date in dates:
            combinations.add(f"{name}{date}")
    
    return combinations


# ❌ Malo
def genComb(n,d,doc):
    c=set()
    for i in n:
        for j in d:
            c.add(f"{i}{j}")
    return c
```

### Convenciones de Nombres

- **Clases**: `PascalCase` (ej: `NameGenerator`, `DateGenerator`)
- **Funciones/Métodos**: `snake_case` (ej: `generate_entries`, `parse_dates`)
- **Constantes**: `UPPER_SNAKE_CASE` (ej: `COMMON_SYMBOLS`, `MAX_LENGTH`)
- **Variables**: `snake_case` (ej: `user_names`, `birth_dates`)

### Documentación

Todos los módulos, clases y funciones públicas deben tener docstrings:

```python
def my_function(param1, param2):
    """
    Descripción breve de una línea.
    
    Descripción más detallada si es necesaria.
    
    Args:
        param1 (type): Descripción del parámetro 1
        param2 (type): Descripción del parámetro 2
        
    Returns:
        type: Descripción del valor de retorno
        
    Raises:
        ExceptionType: Descripción de cuándo se lanza
        
    Examples:
        >>> my_function("test", 123)
        'result'
    """
    pass
```

### Mensajes de Commit

```
Tipo: Resumen breve (50 caracteres o menos)

Descripción más detallada si es necesaria (72 caracteres por línea).
Explica el problema que este commit resuelve y por qué se hizo el
cambio de esta manera.

- Punto 1 sobre el cambio
- Punto 2 sobre el cambio

Resolves: #123
See also: #456, #789
```

## 📁 Estructura del Proyecto

```
Easy-DictGenerator/
├── dic-gen.py              # Script principal
├── generators/             # Módulos generadores
│   ├── __init__.py
│   ├── base_generator.py
│   ├── name_generator.py
│   ├── date_generator.py
│   ├── document_generator.py
│   ├── contact_generator.py
│   ├── combination_generator.py
│   ├── transformation_generator.py
│   ├── symbol_generator.py
│   └── README.md
├── README.md
├── CONTRIBUTING.md
├── LICENSE
├── ejemplos.md
├── requirements.txt
└── .gitignore
```

### Agregar un Nuevo Generador

1. Crea un archivo en `generators/nuevo_generador.py`
2. Hereda de `BaseGenerator`
3. Implementa el método `generate()`
4. Agrégalo a `generators/__init__.py`
5. Úsalo en `dic-gen.py`
6. Documenta en `generators/README.md`

Ejemplo:

```python
# generators/nuevo_generador.py
from .base_generator import BaseGenerator

class NuevoGenerador(BaseGenerator):
    """Descripción del generador"""
    
    def generate(self, param1=None, param2=None):
        """
        Genera entradas específicas.
        
        Args:
            param1: Descripción
            param2: Descripción
            
        Returns:
            set: Entradas generadas
        """
        self.clear()
        
        # Tu lógica aquí
        
        return self.entries
```

## ✅ Checklist para Pull Request

Antes de enviar tu Pull Request, verifica que:

- [ ] El código sigue la guía de estilo del proyecto
- [ ] Has agregado/actualizado docstrings
- [ ] Has probado tu código localmente
- [ ] Los cambios funcionan en Python 3.6+
- [ ] Has actualizado la documentación si es necesario
- [ ] Tu commit tiene un mensaje descriptivo
- [ ] Has referenciado los issues relacionados

## 🐛 Reportar Vulnerabilidades de Seguridad

Si descubres una vulnerabilidad de seguridad, **NO** abras un issue público. En su lugar:

1. Envía un email a [tu-email] describiendo la vulnerabilidad
2. Proporciona los pasos para reproducir el problema
3. Espera una respuesta antes de divulgar públicamente

## 💡 Ideas para Contribuir

### Generadores Nuevos
- Generador de emails comunes
- Generador de usernames típicos
- Generador de patrones de teclado
- Generador basado en diccionarios de idiomas

### Mejoras de Funcionalidad
- Soporte para múltiples archivos de salida
- Generación paralela para listas grandes
- Interfaz gráfica (GUI)
- API REST

### Documentación
- Traducciones a otros idiomas
- Más ejemplos de uso
- Videos tutoriales
- Guías de casos de uso específicos

### Testing
- Tests unitarios
- Tests de integración
- Benchmarks de rendimiento

## 📚 Recursos Adicionales

- [Documentación de Python](https://docs.python.org/)
- [PEP 8 - Guía de Estilo](https://www.python.org/dev/peps/pep-0008/)
- [Cómo hacer un buen Pull Request](https://github.com/blog/1943-how-to-write-the-perfect-pull-request)
- [OSINT Framework](https://osintframework.com/)

## 🙏 Reconocimientos

Todas las contribuciones son valoradas y reconocidas. Los contribuidores serán listados en el README.md.

---

## 📞 ¿Preguntas?

Si tienes preguntas sobre cómo contribuir, no dudes en:

- Abrir un issue con la etiqueta `question`
- Contactar a los mantenedores
- Revisar issues existentes

¡Gracias por contribuir a Easy-DictGenerator! 🚀
