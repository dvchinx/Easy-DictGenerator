---
name: 🚀 Nuevo Generador
about: Propuesta para agregar un nuevo tipo de generador
title: '[GENERATOR] '
labels: enhancement, generator
assignees: ''

---

## 🚀 Nombre del Generador Propuesto
<!-- ej: "Email Generator", "Keyboard Pattern Generator", etc. -->

## 🎯 Propósito
<!-- ¿Qué tipo de entradas generaría este generador? -->

## 💡 Funcionalidad
<!-- Describe cómo funcionaría este generador -->

### Entradas Esperadas
```python
# Ejemplo de parámetros que recibiría
generator.generate(
    param1="ejemplo",
    param2=["lista", "de", "valores"],
    variaciones=True
)
```

### Salidas Esperadas
<!-- Ejemplos de lo que generaría -->

```
entrada1
entrada2
entrada3
```

## 📊 Casos de Uso
<!-- ¿Cuándo sería útil este generador? -->

1. **Caso 1:** 
2. **Caso 2:** 
3. **Caso 3:** 

## 🔄 Integración
<!-- ¿Cómo se integraría con los generadores existentes? -->

- [ ] Funcionaría de forma independiente
- [ ] Se combinaría con NameGenerator
- [ ] Se combinaría con DateGenerator
- [ ] Se combinaría con otros generadores
- [ ] Requeriría un nuevo tipo de combinación

## 🎨 Diseño Propuesto

```python
# Pseudocódigo o estructura del generador
from .base_generator import BaseGenerator

class NuevoGenerador(BaseGenerator):
    def generate(self, param1=None, param2=None):
        """
        Genera [tipo de entradas]
        
        Args:
            param1: Descripción
            param2: Descripción
            
        Returns:
            set: Entradas generadas
        """
        self.clear()
        
        # Lógica del generador
        
        return self.entries
```

## 📝 Parámetros de CLI
<!-- ¿Qué parámetros de línea de comandos necesitaría? -->

```bash
python dic-gen.py --nuevo-parametro "valor" -o output.txt
```

## 🔗 Referencias
<!-- Enlaces a recursos, ejemplos, documentación técnica, etc. -->

## 🏗️ Complejidad Estimada
<!-- ¿Qué tan complejo sería implementar esto? -->

- [ ] Bajo (< 100 líneas de código)
- [ ] Medio (100-300 líneas)
- [ ] Alto (> 300 líneas)

## 📚 Documentación Necesaria
<!-- ¿Qué documentación habría que crear/actualizar? -->

- [ ] Docstrings en el código
- [ ] README.md principal
- [ ] generators/README.md
- [ ] ejemplos.md
- [ ] CONTRIBUTING.md

## ✅ Checklist
- [ ] He buscado si ya existe un generador similar
- [ ] He explicado claramente el propósito y utilidad
- [ ] He proporcionado ejemplos de uso
- [ ] He considerado la integración con otros generadores
- [ ] Estoy dispuesto a contribuir con la implementación

## 🤝 Contribución
<!-- ¿Planeas implementar esto? -->

- [ ] Puedo implementar este generador
- [ ] Necesitaría ayuda para implementarlo
- [ ] Solo estoy proponiendo la idea

## 🎯 Prioridad Sugerida
<!-- ¿Qué tan importante consideras esta adición? -->

- [ ] Alta (muy común y útil)
- [ ] Media (útil en casos específicos)
- [ ] Baja (nice to have)

## 💬 Comentarios Adicionales
<!-- Cualquier otra información relevante -->
