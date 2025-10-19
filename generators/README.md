# 📦 Módulos Generadores

Esta carpeta contiene los generadores modulares especializados para el OSINT Dictionary Generator. Cada generador se encarga de un tipo específico de datos.

## 🏗️ Estructura

```
generators/
├── __init__.py                    # Exporta todos los generadores
├── base_generator.py              # Clase base abstracta
├── name_generator.py              # Generador de nombres y apellidos
├── date_generator.py              # Generador de fechas
├── document_generator.py          # Generador de documentos de identidad
├── contact_generator.py           # Generador de información de contacto
├── combination_generator.py       # Generador de combinaciones
└── transformation_generator.py    # Generador de transformaciones
```

## 📋 Descripción de Módulos

### `base_generator.py`
Clase base abstracta que define la interfaz común para todos los generadores.

**Métodos principales:**
- `generate(**kwargs)`: Método abstracto que cada generador debe implementar
- `get_entries()`: Retorna las entradas generadas
- `clear()`: Limpia las entradas
- `_parse_list(value)`: Utilidad para parsear listas separadas por comas

### `name_generator.py`
Genera variaciones de nombres, apellidos y apodos.

**Características:**
- Combina nombres con apellidos de múltiples formas
- Genera iniciales
- Usa diferentes separadores (`.`, `_`, `-`)
- Combina apodos con apellidos

**Ejemplo de uso:**
```python
from generators.name_generator import NameGenerator

gen = NameGenerator()
entries = gen.generate(
    nombres=["Juan", "John"],
    apellidos=["Pérez"],
    apodos=["Juanito"],
    variaciones=True
)
# Genera: Juan, Pérez, Juanito, JuanPérez, Juan.Pérez, JPérez, etc.
```

### `date_generator.py`
Genera variaciones de fechas de nacimiento en múltiples formatos.

**Características:**
- Parsea fechas en formato DD/MM/AAAA o DD-MM-AAAA
- Genera formatos numéricos (01011990, 19900101, etc.)
- Genera formatos con separadores
- Extrae año completo y corto
- Extrae día y mes

**Ejemplo de uso:**
```python
from generators.date_generator import DateGenerator

gen = DateGenerator()
entries = gen.generate(
    fechas_str=["15/03/1990"],
    variaciones=True
)
# Genera: 15031990, 150390, 19900315, 15/03/1990, 1990, 90, etc.
```

### `document_generator.py`
Genera variaciones de documentos de identidad (cédulas, DNI, pasaportes).

**Características:**
- Extrae últimos 4, 6 dígitos
- Extrae primeros 4 dígitos
- Elimina caracteres especiales
- Útil para combinaciones posteriores

**Ejemplo de uso:**
```python
from generators.document_generator import DocumentGenerator

gen = DocumentGenerator()
entries = gen.generate(
    cedulas=["V12345678", "E9876543"],
    variaciones=True
)
# Genera: V12345678, 5678, 345678, 1234, 12345678, etc.
```

### `contact_generator.py`
Genera variaciones de información de contacto.

**Características:**
- **Teléfonos**: Extrae solo números, últimos 4 y 7 dígitos
- **Emails**: Extrae username, dominio, versiones sin puntos
- **Direcciones**: Divide en partes, genera versión sin espacios

**Ejemplo de uso:**
```python
from generators.contact_generator import ContactGenerator

gen = ContactGenerator()
entries = gen.generate(
    telefonos=["555-1234"],
    emails=["juan.perez@mail.com"],
    direcciones=["Calle 123, Ciudad"],
    variaciones=True
)
# Genera: 555-1234, 5551234, 1234, juan.perez, juanperez, mail, etc.
```

### `combination_generator.py`
Genera combinaciones inteligentes entre diferentes tipos de datos.

**Características:**
- **Nombres + Fechas**: Juan1990, Juan90, Juan0101, etc.
- **Nombres + Documentos**: Juan1234 (últimos dígitos)
- **Mascotas + Fechas**: Rex1990, Luna95
- **Empresas + Fechas**: TechCorp2020
- **Palabras + Todo**: Combinaciones con palabras personalizadas

**Ejemplo de uso:**
```python
from generators.combination_generator import CombinationGenerator
from generators.date_generator import DateGenerator

date_gen = DateGenerator()
fechas = date_gen.get_parsed_dates(["15/03/1990"])

comb_gen = CombinationGenerator()
entries = comb_gen.generate(
    nombres=["Juan"],
    fechas=fechas,
    cedulas=["12345678"],
    mascotas=["Rex"]
)
# Genera: Juan1990, Juan90, Juan5678, Rex1990, etc.
```

### `transformation_generator.py`
Aplica transformaciones de texto a entradas existentes.

**Características:**
- **Case transformations**: lower, UPPER, Capitalize, Title
- **Leet speak**: Sustituciones l33t (a→4, e→3, i→1, o→0, etc.)
- **Sustituciones comunes**: a→@, s→$, o→0, i→!, e→&

**Ejemplo de uso:**
```python
from generators.transformation_generator import TransformationGenerator

gen = TransformationGenerator()
original = {"JuanPerez"}

# Transformaciones básicas
entries = gen.generate(original)
# Genera: JuanPerez, juanperez, JUANPEREZ, Juanperez, Juan Perez

# Leet speak
gen.apply_leet_speak(original)
# Genera: Ju4nP3r3z, Juan1337, etc.

# Sustituciones
gen.apply_common_substitutions(original)
# Genera: Ju@nPerez, Ju4nP3r3z, etc.
```

## 🔄 Flujo de Trabajo

El script principal (`dic-gen.py`) utiliza estos generadores en el siguiente orden:

1. **NameGenerator** → Genera nombres y variaciones
2. **DateGenerator** → Genera fechas y variaciones
3. **DocumentGenerator** → Genera documentos y variaciones
4. **ContactGenerator** → Genera contactos y variaciones
5. **Agregar datos adicionales** → Mascotas, empresas, palabras
6. **CombinationGenerator** → Combina todos los datos anteriores
7. **TransformationGenerator** → Aplica transformaciones finales

## 🎯 Ventajas de la Arquitectura Modular

### ✅ Separación de Responsabilidades
Cada generador tiene una función específica y bien definida.

### ✅ Reusabilidad
Los generadores pueden usarse de forma independiente en otros proyectos.

### ✅ Mantenibilidad
Fácil de mantener y actualizar cada módulo sin afectar los demás.

### ✅ Testabilidad
Cada generador puede probarse de forma aislada.

### ✅ Extensibilidad
Agregar nuevos generadores es sencillo siguiendo la clase base.

## 🧪 Testing Individual

Puedes probar cada generador de forma independiente:

```python
# test_generators.py
from generators.name_generator import NameGenerator
from generators.date_generator import DateGenerator

# Test NameGenerator
name_gen = NameGenerator()
names = name_gen.generate(
    nombres=["Carlos"],
    apellidos=["García"],
    variaciones=True
)
print(f"Nombres generados: {len(names)}")
print(sorted(names))

# Test DateGenerator
date_gen = DateGenerator()
dates = date_gen.generate(
    fechas_str=["01/01/1990"],
    variaciones=True
)
print(f"Fechas generadas: {len(dates)}")
print(sorted(dates))
```

## 📚 Crear un Nuevo Generador

Para crear un nuevo generador:

1. Hereda de `BaseGenerator`
2. Implementa el método `generate()`
3. Retorna un `set` de entradas
4. Agrégalo a `__init__.py`

```python
# mi_nuevo_generador.py
from .base_generator import BaseGenerator

class MiNuevoGenerador(BaseGenerator):
    def generate(self, datos=None, variaciones=False):
        self.clear()
        
        # Tu lógica aquí
        if datos:
            self.entries.update(datos)
        
        if variaciones:
            self._generar_variaciones(datos)
        
        return self.entries
    
    def _generar_variaciones(self, datos):
        # Lógica de variaciones
        pass
```

## 🔗 Integración con dic-gen.py

El script principal importa y usa todos los generadores:

```python
from generators.name_generator import NameGenerator
from generators.date_generator import DateGenerator
# ... otros imports

class OSINTDictionaryGenerator:
    def __init__(self, args):
        # Inicializar generadores
        self.name_gen = NameGenerator()
        self.date_gen = DateGenerator()
        # ... otros generadores
    
    def _generate_entries(self):
        # Usar generadores
        self.entries.update(
            self.name_gen.generate(...)
        )
        # ...
```

## 📖 Documentación Adicional

Para más información sobre cómo usar el generador completo, consulta:
- `README.md` - Documentación principal
- `ejemplos.md` - Ejemplos de uso
- `dic-gen.py` - Script principal

## 🤝 Contribuir

Si quieres agregar un nuevo generador o mejorar uno existente:
1. Sigue la estructura de `BaseGenerator`
2. Documenta tu código
3. Agrega ejemplos de uso
4. Actualiza este README
