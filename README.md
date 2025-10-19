<div align="center">

# 🔍 OSINT Dictionary Generator

[![Python Version](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)]()

**Generador de diccionarios profesional optimizado en español**

*Crea listas de palabras personalizadas basadas en información personal para auditorías de seguridad y pruebas de penetración autorizadas*

[Características](#-características) • [Instalación](#-instalación) • [Uso](#-uso) • [Documentación](#-documentación-completa) • [Ejemplos](#-ejemplos-rápidos)

</div>

---

## 📋 Descripción

**OSINT Dictionary Generator** es una herramienta de línea de comandos que genera diccionarios personalizados a partir de información personal recopilada mediante técnicas OSINT. Utiliza una arquitectura modular para combinar y transformar datos de manera inteligente, generando miles de variaciones potenciales.

### 🎯 ¿Para qué sirve?

- ✅ **Auditorías de seguridad** - Pruebas de fortaleza de contraseñas
- ✅ **Pentesting autorizado** - Ataques de diccionario en evaluaciones de seguridad
- ✅ **Recuperación de contraseñas** - Recuperar tus propias contraseñas olvidadas
- ✅ **Investigaciones OSINT** - Búsquedas en redes sociales y plataformas
- ✅ **Educación en ciberseguridad** - Aprendizaje sobre seguridad de contraseñas

### 🔑 Tipos de datos soportados

| Categoría | Datos |
|-----------|-------|
| 👤 **Personal** | Nombres, apellidos, apodos, fechas de nacimiento |
| 📄 **Documentos** | Cédulas, DNI, pasaportes, documentos de identidad |
| 📞 **Contacto** | Teléfonos, emails, direcciones |
| ℹ️ **Adicional** | Mascotas, empresas, palabras personalizadas |
| ⚙️ **Transformaciones** | Variaciones, combinaciones, símbolos, mayúsculas/minúsculas |

---

## ⚠️ Aviso Legal

> **ADVERTENCIA IMPORTANTE**
> 
> Esta herramienta está diseñada **exclusivamente** para:
> - ✅ Uso educativo y de investigación
> - ✅ Auditorías de seguridad autorizadas
> - ✅ Recuperación de contraseñas propias
> - ✅ Investigaciones OSINT legales con consentimiento
>
> ❌ **NO usar para**:
> - Acceso no autorizado a sistemas
> - Violación de privacidad
> - Cualquier actividad ilegal
>
> **El autor no se hace responsable del uso indebido de esta herramienta.**

---

## ✨ Características

- 🎨 **Arquitectura Modular** - Generadores especializados por tipo de dato
- 🔄 **Combinaciones Inteligentes** - Miles de variaciones automáticas
- 🔤 **Transformaciones** - Mayúsculas, minúsculas, capitalize, leet speak
- 🔣 **Símbolos** - Agregado automático de símbolos comunes (!, @, #, etc.)
- � **Filtros de Longitud** - Control de longitud mínima y máxima
- 📊 **Estadísticas** - Reporte detallado de entradas generadas
- 💾 **Sin Duplicados** - Eliminación automática de entradas repetidas
- 🚀 **Alto Rendimiento** - Generación rápida de diccionarios extensos

---

## �🚀 Instalación

### Requisitos Previos

- Python 3.6 o superior
- Sistema operativo: Windows, Linux o macOS

### Instalación

```bash
# Clonar el repositorio
git clone https://github.com/yourusername/Dictionary-Generator.git

# Entrar al directorio
cd Dictionary-Generator

# Listo para usar (sin dependencias externas)
python dic-gen.py --help
```

---

## 📖 Uso Básico

### Sintaxis

```bash
python dic-gen.py [PARÁMETROS] -o <archivo_salida>
```

---

## 📋 Tabla de Parámetros

### 👤 Datos Personales

| Parámetro | Alias | Tipo | Descripción | Ejemplo |
|-----------|-------|------|-------------|---------|
| `--nombre` | `-n` | String | Nombre(s) de la persona | `"Juan,Carlos"` |
| `--apellido` | `-a` | String | Apellido(s) de la persona | `"Pérez,García"` |
| `--apodo` | - | String | Apodo(s) o alias | `"Juancho,JGarcia"` |
| `--fecha-nacimiento` | `-f` | String | Fecha(s) DD/MM/AAAA | `"15/03/1990"` |

### 📄 Documentos e Identificación

| Parámetro | Alias | Tipo | Descripción | Ejemplo |
|-----------|-------|------|-------------|---------|
| `--cedula` | `-c` | String | Cédula/DNI/Documento | `"12345678,V12345678"` |

### 📞 Información de Contacto

| Parámetro | Alias | Tipo | Descripción | Ejemplo |
|-----------|-------|------|-------------|---------|
| `--telefono` | `-t` | String | Número(s) de teléfono | `"555-1234,04141234567"` |
| `--email` | `-e` | String | Dirección(es) de email | `"user@mail.com"` |
| `--direccion` | `-d` | String | Dirección(es) o ubicaciones | `"Caracas,Venezuela"` |

### ℹ️ Información Adicional

| Parámetro | Alias | Tipo | Descripción | Ejemplo |
|-----------|-------|------|-------------|---------|
| `--empresa` | - | String | Empresa(s) donde trabaja | `"TechCorp,StartupXYZ"` |
| `--mascota` | - | String | Nombre(s) de mascota(s) | `"Rex,Luna"` |
| `--palabras` | `-p` | String | Palabras personalizadas | `"palabra1,palabra2"` |

### ⚙️ Opciones de Generación

| Parámetro | Tipo | Descripción | Genera |
|-----------|------|-------------|--------|
| `--variaciones-nombres` | Flag | Variaciones de nombres | `JuanPérez`, `Juan.Pérez`, `JPérez` |
| `--variaciones-fechas` | Flag | Variaciones de fechas | `15031990`, `1990`, `90`, `1503` |
| `--combinaciones` | Flag | Combinaciones de datos | `Juan1990`, `Juan5678`, `AC12345678` |
| `--transformaciones` | Flag | Transformaciones de texto | `JUAN`, `juan`, `Juan` |
| `--simbolos` | Flag | Agregar símbolos al final | `Juan!`, `Juan@`, `Juan123` |
| `--simbolos-modo` | Choice | Modo de símbolos | `simple`, `common`, `extended`, `all` |
| `--todo` | Flag | Activa TODAS las opciones | - |

### 🔧 Opciones de Filtrado

| Parámetro | Tipo | Por Defecto | Descripción |
|-----------|------|-------------|-------------|
| `--min-length` | Integer | `6` | Longitud mínima de caracteres |
| `--max-length` | Integer | - | Longitud máxima de caracteres (opcional) |

### 📂 Salida

| Parámetro | Alias | Tipo | Obligatorio | Descripción |
|-----------|-------|------|-------------|-------------|
| `--output` | `-o` | String | ✅ Sí | Ruta del archivo de salida |

---

## 🎯 Modos de Símbolos

| Modo | Descripción | Símbolos Incluidos |
|------|-------------|-------------------|
| `simple` | Símbolos individuales básicos | `!`, `@`, `#`, `$`, `%`, `^`, `&`, `*`, `.` |
| `common` | Combinaciones comunes (por defecto) | `!`, `!!`, `!!!`, `@`, `#`, `*`, `.*`, `123`, `!@#` |
| `extended` | Incluye números 0-9 | Todo lo anterior + `0-9` |
| `all` | Todas las variaciones posibles | Todo lo anterior + más combinaciones |

---

## 💡 Ejemplos de Uso

### Diccionario Básico
```bash
python dic-gen.py -n "Juan" -a "Pérez" -o diccionario.txt
```

### Diccionario Completo con Todas las Opciones
```bash
python dic-gen.py -n "Pedro,Pete" -a "Sánchez,Sanchez" -f "01/01/1985" -c "12345678" --apodo "Pedrito" --telefono "555-1234" --mascota "Rex,Toby" --empresa "TechCorp" --variaciones-nombres --variaciones-fechas --combinaciones --transformaciones -o diccionario_completo.txt
```

### Múltiples Valores
```bash
python dic-gen.py -n "Carlos,Charlie,Carlitos" -a "García,Garcia" -f "20/07/1988,20-07-1988" -c "V12345678,12345678" --todo -o dict_carlos.txt
```

## 📈 Estadísticas

El generador muestra estadísticas al finalizar:
```
✓ Diccionario generado exitosamente: diccionario.txt
  Total de entradas: 1547

📊 Estadísticas:
  • Nombres: 2
  • Apellidos: 1
  • Fechas de nacimiento: 1
  • Mascotas: 1
```

## 📝 Notas

- Use comas (`,`) para separar múltiples valores en cada parámetro
- Las fechas deben estar en formato DD/MM/AAAA o DD-MM-AAAA
- Las entradas duplicadas se eliminan automáticamente
- El archivo de salida se sobrescribirá si ya existe
- Los directorios se crean automáticamente si no existen

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas y apreciadas! Este proyecto es de código abierto y se beneficia de la comunidad.

### 🚀 Cómo Contribuir

1. **🍴 Fork** el repositorio
2. **🌿 Crea** tu rama de feature (`git checkout -b feature/AmazingFeature`)
3. **💾 Commit** tus cambios (`git commit -m 'feat: Add AmazingFeature'`)
4. **📤 Push** a la rama (`git push origin feature/AmazingFeature`)
5. **🔀 Abre** un Pull Request

### 📖 Guías

- **[CONTRIBUTING.md](CONTRIBUTING.md)** - Guía completa de contribución
- **[Código de Conducta](CONTRIBUTING.md#código-de-conducta)** - Normas de la comunidad
- **[Issue Templates](.github/ISSUE_TEMPLATE/)** - Plantillas para reportar bugs o sugerir features

### 💡 Formas de Contribuir

- 🐛 **Reportar bugs** - Usa el [bug report template](.github/ISSUE_TEMPLATE/bug_report.md)
- ✨ **Sugerir features** - Usa el [feature request template](.github/ISSUE_TEMPLATE/feature_request.md)
- 📚 **Mejorar documentación** - Usa el [documentation template](.github/ISSUE_TEMPLATE/documentation.md)
- 🚀 **Proponer generadores** - Usa el [new generator template](.github/ISSUE_TEMPLATE/new_generator.md)
- 💻 **Contribuir código** - Revisa los [issues abiertos](https://github.com/dvchinx/Easy-DictGenerator/issues)
- ⭐ **Dar una estrella** - ¡Ayuda a que más personas encuentren el proyecto!

### 🏷️ Good First Issues

¿Primera vez contribuyendo? Busca issues etiquetados como:
- `good first issue` - Perfectos para empezar
- `help wanted` - Necesitamos ayuda
- `documentation` - Mejoras en docs

## 📄 Licencia

MIT License - Ver archivo LICENSE para más detalles

## 👨‍💻 Autor

dvchinx - Dictionary Generator

## 🔗 Enlaces Relacionados

- [OSINT Framework](https://osintframework.com/)
- [Documentación de Python](https://docs.python.org/)
- [Guía de OSINT](https://www.osintdojo.com/)

---

⭐ Si este proyecto te fue útil, considera darle una estrella en GitHub
