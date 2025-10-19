# 📚 Resumen de Documentación para Contribuidores

Este documento proporciona una guía rápida de todos los recursos disponibles para contribuir al proyecto **Easy-DictGenerator**.

## 📂 Estructura de Documentación

```
Easy-DictGenerator/
│
├── 📄 README.md                          # Documentación principal del proyecto
├── 📖 CONTRIBUTING.md                    # Guía completa de contribución
├── 📜 CODE_OF_CONDUCT.md                 # Código de conducta
├── 📝 ejemplos.md                        # Ejemplos detallados de uso
├── 📋 LICENSE                            # Licencia MIT
│
├── .github/
│   ├── 📋 PULL_REQUEST_TEMPLATE.md      # Template para PRs
│   │
│   ├── ISSUE_TEMPLATE/
│   │   ├── 🐛 bug_report.md             # Reportar bugs
│   │   ├── ✨ feature_request.md        # Solicitar features
│   │   ├── 📚 documentation.md          # Mejorar docs
│   │   ├── ❓ question.md               # Hacer preguntas
│   │   ├── 🔒 security.md               # Reportar seguridad
│   │   ├── 🚀 new_generator.md          # Proponer generadores
│   │   └── ⚙️ config.yml                # Configuración de templates
│   │
│   └── workflows/
│       └── 🤖 greetings.yml             # Saludo automático a nuevos contribuidores
│
└── generators/
    └── 📖 README.md                      # Documentación de generadores
```

## 🎯 Guía Rápida por Tipo de Contribución

### 🐛 Reportar un Bug

1. **Busca** si el bug ya fue reportado
2. **Usa** el template: [bug_report.md](.github/ISSUE_TEMPLATE/bug_report.md)
3. **Incluye**:
   - Descripción clara del bug
   - Pasos para reproducir
   - Comportamiento esperado vs actual
   - Versión de Python y SO
   - Comando ejecutado completo
   - Logs o mensajes de error

📝 [Crear Bug Report](https://github.com/dvchinx/Easy-DictGenerator/issues/new?template=bug_report.md)

---

### ✨ Sugerir un Feature

1. **Verifica** que no exista una solicitud similar
2. **Usa** el template: [feature_request.md](.github/ISSUE_TEMPLATE/feature_request.md)
3. **Explica**:
   - Problema que resuelve
   - Solución propuesta
   - Ejemplo de uso
   - Casos de uso específicos

📝 [Solicitar Feature](https://github.com/dvchinx/Easy-DictGenerator/issues/new?template=feature_request.md)

---

### 🚀 Proponer un Nuevo Generador

1. **Usa** el template: [new_generator.md](.github/ISSUE_TEMPLATE/new_generator.md)
2. **Define**:
   - Propósito del generador
   - Funcionalidad esperada
   - Ejemplos de entrada/salida
   - Casos de uso
   - Diseño propuesto

📝 [Proponer Generador](https://github.com/dvchinx/Easy-DictGenerator/issues/new?template=new_generator.md)

---

### 📚 Mejorar Documentación

1. **Usa** el template: [documentation.md](.github/ISSUE_TEMPLATE/documentation.md)
2. **Especifica**:
   - Qué sección necesita mejora
   - Qué es confuso o incompleto
   - Mejora propuesta
   - Audiencia objetivo

📝 [Mejorar Documentación](https://github.com/dvchinx/Easy-DictGenerator/issues/new?template=documentation.md)

---

### ❓ Hacer una Pregunta

1. **Busca** primero en issues cerrados
2. **Revisa** la documentación
3. **Usa** el template: [question.md](.github/ISSUE_TEMPLATE/question.md)

📝 [Hacer Pregunta](https://github.com/dvchinx/Easy-DictGenerator/issues/new?template=question.md)

---

### 💻 Contribuir Código

1. **Lee** [CONTRIBUTING.md](CONTRIBUTING.md)
2. **Fork** el repositorio
3. **Crea** una rama: `git checkout -b feature/MiFeature`
4. **Desarrolla** siguiendo las guías de estilo
5. **Prueba** tu código
6. **Commit**: `git commit -m 'feat: Add MiFeature'`
7. **Push**: `git push origin feature/MiFeature`
8. **Abre** un Pull Request usando el [template](PULL_REQUEST_TEMPLATE.md)

📝 [Crear Pull Request](https://github.com/dvchinx/Easy-DictGenerator/compare)

---

## 📖 Documentos Clave

| Documento | Descripción | Cuándo Usarlo |
|-----------|-------------|---------------|
| [README.md](README.md) | Documentación principal | Entender el proyecto |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Guía de contribución | Antes de contribuir |
| [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | Código de conducta | Normas de la comunidad |
| [ejemplos.md](ejemplos.md) | Ejemplos de uso | Aprender a usar |
| [generators/README.md](generators/README.md) | Docs de generadores | Desarrollar generadores |

### Labels Importantes

- `good first issue` - Perfecto para empezar
- `bug` - Algo no funciona
- `enhancement` - Nueva característica
- `documentation` - Mejoras en docs
- `question` - Preguntas generales del proyecto

## ✅ Checklist del Contribuidor

### Antes de Empezar
- [ ] He leído [CONTRIBUTING.md](CONTRIBUTING.md)
- [ ] He leído el [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- [ ] He buscado issues similares
- [ ] Entiendo el alcance del proyecto

### Durante el Desarrollo
- [ ] Mi código sigue el estilo del proyecto (PEP 8)
- [ ] He agregado docstrings
- [ ] He probado mi código localmente
- [ ] No rompe funcionalidad existente
- [ ] He actualizado la documentación

### Antes del Pull Request
- [ ] Los commits tienen mensajes descriptivos
- [ ] He sincronizado con la rama main
- [ ] No hay conflictos de merge
- [ ] He completado el checklist del PR template

## 🎨 Guías de Estilo

### Python Code Style
- Seguir [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Usar `snake_case` para funciones y variables
- Usar `PascalCase` para clases
- Docstrings en todas las funciones públicas

### Commit Messages
```
tipo: Descripción breve (50 caracteres)

Descripción detallada (opcional)

Refs: #123
```

**Tipos:**
- `feat:` Nueva característica
- `fix:` Corrección de bug
- `docs:` Documentación
- `style:` Formato
- `refactor:` Refactorización
- `test:` Tests
- `chore:` Mantenimiento

### Pull Requests
- Título descriptivo
- Descripción completa usando el template
- Referenciar issues: `Closes #123`
- Screenshots si aplica

## 🚀 Proceso de Revisión

1. **Creación** - Creas el PR con el template completo
2. **Revisión Automática** - GitHub Actions verifica formato
3. **Revisión Humana** - Un mantenedor revisa el código
4. **Feedback** - Se solicitan cambios si es necesario
5. **Aprobación** - El PR es aprobado
6. **Merge** - Se integra a la rama main

## 🤝 Comunidad

### Canales de Comunicación
- **Issues** - Para bugs, features y preguntas
- **Pull Requests** - Para contribuciones de código
- **Discussions** - Para discusiones generales (si está habilitado)

### Expectativas de Respuesta
- **Issues:** 24-48 horas
- **Pull Requests:** 48-72 horas
- **Preguntas:** 24 horas

## 🎓 Recursos para Aprender

### Git y GitHub
- [Pro Git Book](https://git-scm.com/book/en/v2)
- [GitHub Guides](https://guides.github.com/)
- [First Contributions](https://github.com/firstcontributions/first-contributions)

### Python
- [Python Docs](https://docs.python.org/)
- [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- [Real Python](https://realpython.com/)

### OSINT
- [OSINT Framework](https://osintframework.com/)
- [OSINT Dojo](https://www.osintdojo.com/)

## 💡 Ideas de Contribución

### Código
- [ ] Implementar nuevos generadores
- [ ] Mejorar rendimiento
- [ ] Agregar tests
- [ ] Refactorizar código existente

### Documentación
- [ ] Traducir a otros idiomas
- [ ] Agregar más ejemplos
- [ ] Crear tutoriales en video
- [ ] Mejorar docstrings

### Comunidad
- [ ] Responder preguntas
- [ ] Revisar PRs
- [ ] Reportar bugs
- [ ] Compartir casos de uso

## 📞 Contacto

- **Repositorio:** [Easy-DictGenerator](https://github.com/dvchinx/Easy-DictGenerator)
- **Issues:** [Abrir Issue](https://github.com/dvchinx/Easy-DictGenerator/issues/new/choose)
- **Mantenedor:** [@dvchinx](https://github.com/dvchinx)

---

## 🙏 Agradecimientos

Gracias por considerar contribuir a Easy-DictGenerator. Cada contribución, sin importar cuán pequeña sea, es valiosa y ayuda a mejorar el proyecto para toda la comunidad.

¡Esperamos tu contribución! 🚀

---

<div align="center">

**[⬆ Volver arriba](#-resumen-de-documentación-para-contribuidores)**

</div>
