# 📚 Ejemplos Detallados de Uso

## 🎓 Ejemplos Básicos

### 1. Solo Nombre
```bash
python dic-gen.py -n "Juan" -o dict_juan.txt
```
**Salida**: Juan

---

### 2. Nombre y Apellido
```bash
python dic-gen.py -n "Juan" -a "Pérez" -o dict_juan_perez.txt
```
**Salida**: 
- Juan
- Pérez

---

### 3. Con Variaciones de Nombres
```bash
python dic-gen.py -n "Juan" -a "Pérez" --variaciones-nombres -o dict_variaciones.txt
```
**Salida incluye**:
- Juan
- Pérez
- JuanPérez
- Juan.Pérez
- Juan_Pérez
- PérezJuan
- JPérez
- JuanP

---

## 🎯 Ejemplos Intermedios

### 4. Con Fecha de Nacimiento
```bash
python dic-gen.py -n "María" -f "15/03/1990" --variaciones-fechas -o dict_maria.txt
```
**Salida incluye**:
- María
- 15031990
- 150390
- 19900315
- 900315
- 15/03/1990
- 1990
- 90
- 1503

---

### 5. Nombre + Fecha con Combinaciones
```bash
python dic-gen.py -n "Carlos" -f "20/07/1985" --variaciones-fechas --combinaciones -o dict_carlos.txt
```
**Salida incluye**:
- Carlos
- 20071985
- Carlos1985
- Carlos85
- Carlos2007
- Carlos20071985

---

### 6. Con Cédula
```bash
python dic-gen.py -n "Ana" -c "12345678" --combinaciones -o dict_ana.txt
```
**Salida incluye**:
- Ana
- 12345678
- Ana5678 (últimos 4 dígitos)
- Ana_5678

---

## 🚀 Ejemplos Avanzados

### 7. Perfil Completo Básico
```bash
python dic-gen.py -n "Pedro,Pete" -a "Sánchez" -f "01/01/1990" -c "V98765432" --apodo "Pedrito" --variaciones-nombres --variaciones-fechas --combinaciones -o pedro_completo.txt
```
**Salida incluye**:
- Pedro, Pete, Pedrito, Sánchez
- PedroSánchez, PeteSánchez, PedritoSánchez
- Pedro.Sánchez, Pete.Sánchez
- PSánchez, PedroS
- 01011990, 010190, 19900101
- Pedro1990, Pete1990, Pedrito1990
- Pedro90, Pete90
- Pedro5432, Pete5432 (últimos 4 de cédula)

---

### 8. Con Mascota y Empresa
```bash
python dic-gen.py -n "Laura" -a "Martínez" -f "12/05/1988" --mascota "Luna,Max" --empresa "TechCorp,Innovatech" --combinaciones --variaciones-fechas -o laura_completo.txt
```
**Salida incluye**:
- Laura, Martínez, Luna, Max, TechCorp, Innovatech
- 12051988, 120588, 19880512
- Luna1988, Max1988
- TechCorp1988, Innovatech1988

---

### 9. Todo Activado (Máxima Generación)
```bash
python dic-gen.py -n "Roberto,Rob,Bobby" -a "García,Garcia" -f "25/12/1992" -c "11223344" --apodo "Roby" --telefono "555-1234" --mascota "Rocky" --empresa "StartupXYZ" --todo -o roberto_max.txt
```
**Este comando activa**:
- ✅ Variaciones de nombres
- ✅ Variaciones de fechas
- ✅ Combinaciones
- ✅ Transformaciones (mayúsculas/minúsculas)

**Salida incluye** (cientos de combinaciones):
- Todas las variaciones básicas
- RobertoGarcía, RobGarcia, BobbyGarcía
- roberto1992, ROBERTO1992, Roberto1992
- rocky1992, ROCKY1992
- Roberto3344, rob3344

---

## 🎪 Casos de Uso Específicos

### 10. Auditoría de Empleado
```bash
python dic-gen.py -n "EmpleadoNombre" -a "EmpleadoApellido" -f "15/06/1985" --empresa "NombreEmpresa" -c "12345678" --todo -o auditoria_empleado.txt
```

---

### 11. Investigación OSINT
```bash
python dic-gen.py -n "Objetivo,NickTwitter,NickInstagram" -a "Apellido" -e "email@example.com" --apodo "OnlineNick" --variaciones-nombres --transformaciones -o osint_objetivo.txt
```

---

### 12. Múltiples Fechas
```bash
python dic-gen.py -n "Sofía" -f "10/10/1995,10/10/95,1995" --variaciones-fechas -o sofia_fechas.txt
```

---

### 13. Solo Datos de Contacto
```bash
python dic-gen.py -c "V12345678,12345678" -t "555-9876,04141234567" -e "usuario@mail.com,user@gmail.com" -o contactos.txt
```

---

### 14. Palabras Personalizadas
```bash
python dic-gen.py -n "Diana" -p "Palabra1,Palabra2,Palabra3" --mascota "Michi" --combinaciones -o diana_custom.txt
```

---

### 15. Dirección y Ubicación
```bash
python dic-gen.py -n "Miguel" -d "Caracas,Venezuela,LasCedices" --empresa "PDVSA" -f "01/01/1980" --combinaciones -o miguel_ubicacion.txt
```

---

## 📊 Comparación de Resultados

| Comando | Parámetros | Entradas Aprox. |
|---------|-----------|-----------------|
| `-n "Juan" -o dict.txt` | Solo nombre | 1 |
| `-n "Juan" -a "Pérez" -o dict.txt` | Nombre + Apellido | 2 |
| Anterior + `--variaciones-nombres` | + Variaciones | 15-20 |
| Anterior + `--transformaciones` | + Transformaciones | 60-80 |
| Anterior + `-f "01/01/1990" --variaciones-fechas` | + Fecha | 100-120 |
| Anterior + `--combinaciones` | + Combinaciones | 300-500 |
| `--todo` con 3 nombres, 2 apellidos, fecha, mascota | Completo | 1000-2000+ |

---

## 💡 Tips y Trucos

### Tip 1: Usar Múltiples Variantes de Nombres
```bash
# Incluir nombres completos, apodos, variantes en inglés
python dic-gen.py -n "Francisco,Paco,Frank" -a "Rodríguez,Rodriguez" --todo -o francisco.txt
```

### Tip 2: Fechas en Diferentes Formatos
```bash
# Python acepta ambos formatos automáticamente
python dic-gen.py -n "Test" -f "01/01/1990,01-01-1990" --variaciones-fechas -o test.txt
```

### Tip 3: Combinación de Información Pública
```bash
# Usar información disponible en redes sociales
python dic-gen.py -n "NombrePublico" --apodo "UsernameInstagram,UsernameTwitter" --mascota "NombreMascotaPublica" --todo -o osint_publico.txt
```

### Tip 4: Palabras Relacionadas al Objetivo
```bash
# Incluir hobbies, equipos deportivos, bandas favoritas
python dic-gen.py -n "Usuario" -p "EquipoFutbol,BandaFavorita,Hobby" --combinaciones -o intereses.txt
```

---

## ⚠️ Advertencias Importantes

1. **Siempre usa `--todo` para máxima cobertura** en auditorías de seguridad
2. **Verifica el tamaño del archivo** antes de usar diccionarios muy grandes
3. **Respeta la privacidad** y solo usa con autorización
4. **Combina con otras herramientas** como Hashcat o John the Ripper para uso en pentesting

---

## 🔍 Verificar Resultados

Para ver cuántas entradas generaste:

**Windows PowerShell:**
```powershell
(Get-Content diccionario.txt).Count
```

**Windows CMD:**
```cmd
find /c /v "" diccionario.txt
```

**Linux/Mac:**
```bash
wc -l diccionario.txt
```

---

## 📝 Notas Finales

- Los ejemplos mostrados son ilustrativos
- El número real de entradas varía según los parámetros
- Todas las entradas duplicadas se eliminan automáticamente
- Las entradas se ordenan alfabéticamente en el archivo final
