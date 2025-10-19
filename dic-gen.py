"""
OSINT Dictionary Generator
Genera diccionarios para OSINT basados en información personal
"""

import argparse
import sys
from pathlib import Path

# Importar los generadores modulares
from generators.name_generator import NameGenerator
from generators.date_generator import DateGenerator
from generators.document_generator import DocumentGenerator
from generators.contact_generator import ContactGenerator
from generators.combination_generator import CombinationGenerator
from generators.transformation_generator import TransformationGenerator
from generators.symbol_generator import SymbolGenerator


class OSINTDictionaryGenerator:
    """Generador de diccionarios especializado en OSINT"""
    
    def __init__(self, args):
        """
        Inicializa el generador de diccionarios OSINT
        
        Args:
            args: Argumentos parseados de línea de comandos
        """
        self.args = args
        self.entries = set()  # Usar set para evitar duplicados
        
        # Inicializar generadores especializados
        self.name_gen = NameGenerator()
        self.date_gen = DateGenerator()
        self.doc_gen = DocumentGenerator()
        self.contact_gen = ContactGenerator()
        self.combination_gen = CombinationGenerator()
        self.transformation_gen = TransformationGenerator()
        self.symbol_gen = SymbolGenerator()
        
        # Parsear datos de entrada
        self.nombres = self._parse_list(args.nombre)
        self.apellidos = self._parse_list(args.apellido)
        self.apodos = self._parse_list(args.apodo)
        self.cedulas = self._parse_list(args.cedula)
        self.fechas_str = self._parse_list(args.fecha_nacimiento)
        self.telefonos = self._parse_list(args.telefono)
        self.emails = self._parse_list(args.email)
        self.direcciones = self._parse_list(args.direccion)
        self.empresas = self._parse_list(args.empresa)
        self.mascotas = self._parse_list(args.mascota)
        self.palabras_custom = self._parse_list(args.palabras)
    
    def _parse_list(self, value):
        """Convierte una cadena separada por comas en lista"""
        if not value:
            return []
        return [item.strip() for item in value.split(',') if item.strip()]
    
    def generate(self, output_path):
        """
        Genera el diccionario y lo guarda en la ruta especificada
        
        Args:
            output_path (str): Ruta donde se guardará el diccionario
        """
        try:
            print("🔍 Generando diccionario OSINT...")
            
            # Crear directorio si no existe
            output_file = Path(output_path)
            output_file.parent.mkdir(parents=True, exist_ok=True)
            
            # Generar las entradas del diccionario
            self._generate_entries()
            
            if not self.entries:
                print("⚠ No se generaron entradas. Verifica los parámetros proporcionados.")
                sys.exit(1)
            
            # Aplicar filtros de longitud
            min_length = self.args.min_length if hasattr(self.args, 'min_length') and self.args.min_length else 6
            max_length = self.args.max_length if hasattr(self.args, 'max_length') and self.args.max_length else None
            
            # Filtrar por longitud mínima
            filtered_entries = {entry for entry in self.entries if len(entry) >= min_length}
            
            # Filtrar por longitud máxima (si está definida)
            if max_length:
                filtered_entries = {entry for entry in filtered_entries if len(entry) <= max_length}
            
            # Mostrar cuántas entradas se filtraron
            filtered_count = len(self.entries) - len(filtered_entries)
            if filtered_count > 0:
                length_msg = f"menos de {min_length}"
                if max_length:
                    length_msg = f"fuera del rango {min_length}-{max_length}"
                print(f"  ⚙️  Filtradas {filtered_count} entradas con {length_msg} caracteres")
            
            if not filtered_entries:
                print(f"⚠ No quedaron entradas después de aplicar el filtro de longitud.")
                sys.exit(1)
            
            # Convertir set a lista ordenada
            sorted_entries = sorted(filtered_entries)
            
            # Guardar en archivo
            with open(output_file, 'w', encoding='utf-8') as f:
                for entry in sorted_entries:
                    f.write(f"{entry}\n")
            
            print(f"\n✓ Diccionario generado exitosamente: {output_path}")
            print(f"  Total de entradas: {len(sorted_entries)}")
            length_info = f"≥ {min_length}"
            if max_length:
                length_info = f"{min_length}-{max_length}"
            print(f"  Longitud de entradas: {length_info} caracteres")
            self._print_stats()
            
        except Exception as e:
            print(f"✗ Error al generar el diccionario: {e}", file=sys.stderr)
            sys.exit(1)
    
    def _generate_entries(self):
        """Genera las entradas del diccionario usando los generadores modulares"""
        
        print("📝 Generando entradas...")
        
        # 1. Generar nombres y apellidos
        print("  → Procesando nombres y apellidos...")
        name_entries = self.name_gen.generate(
            nombres=self.nombres,
            apellidos=self.apellidos,
            apodos=self.apodos,
            variaciones=self.args.variaciones_nombres
        )
        self.entries.update(name_entries)
        
        # 2. Generar fechas
        if self.fechas_str:
            print("  → Procesando fechas de nacimiento...")
            date_entries = self.date_gen.generate(
                fechas_str=self.fechas_str,
                variaciones=self.args.variaciones_fechas
            )
            self.entries.update(date_entries)
        
        # 3. Generar documentos
        if self.cedulas:
            print("  → Procesando documentos de identidad...")
            doc_entries = self.doc_gen.generate(
                cedulas=self.cedulas,
                variaciones=True  # Siempre generar variaciones de documentos
            )
            self.entries.update(doc_entries)
        
        # 4. Generar información de contacto
        if self.telefonos or self.emails or self.direcciones:
            print("  → Procesando información de contacto...")
            contact_entries = self.contact_gen.generate(
                telefonos=self.telefonos,
                emails=self.emails,
                direcciones=self.direcciones,
                variaciones=True  # Siempre generar variaciones de contacto
            )
            self.entries.update(contact_entries)
        
        # 5. Agregar mascotas, empresas y palabras personalizadas
        self.entries.update(self.mascotas)
        self.entries.update(self.empresas)
        self.entries.update(self.palabras_custom)
        
        # 6. Generar combinaciones
        if self.args.combinaciones:
            print("  → Generando combinaciones...")
            # Obtener fechas parseadas para combinaciones
            fechas_obj = self.date_gen.get_parsed_dates(self.fechas_str)
            
            combination_entries = self.combination_gen.generate(
                nombres=self.nombres,
                apodos=self.apodos,
                apellidos=self.apellidos,
                fechas=fechas_obj,
                cedulas=self.cedulas,
                mascotas=self.mascotas,
                empresas=self.empresas,
                palabras=self.palabras_custom
            )
            self.entries.update(combination_entries)
        
        # 7. Aplicar transformaciones
        if self.args.transformaciones:
            print("  → Aplicando transformaciones...")
            transformed_entries = self.transformation_gen.generate(self.entries)
            self.entries = transformed_entries
        
        # 8. Agregar símbolos al final
        if self.args.simbolos:
            print("  → Agregando símbolos al final...")
            symbol_mode = self.args.simbolos_modo if hasattr(self.args, 'simbolos_modo') else 'common'
            symbol_entries = self.symbol_gen.generate(self.entries, mode=symbol_mode)
            self.entries = symbol_entries
    
    def _print_stats(self):
        """Imprime estadísticas sobre las entradas generadas"""
        print("\n📊 Estadísticas:")
        if self.nombres:
            print(f"  • Nombres: {len(self.nombres)}")
        if self.apellidos:
            print(f"  • Apellidos: {len(self.apellidos)}")
        if self.apodos:
            print(f"  • Apodos: {len(self.apodos)}")
        if self.cedulas:
            print(f"  • Cédulas/Documentos: {len(self.cedulas)}")
        if self.fechas_str:
            print(f"  • Fechas de nacimiento: {len(self.fechas_str)}")
        if self.telefonos:
            print(f"  • Teléfonos: {len(self.telefonos)}")
        if self.mascotas:
            print(f"  • Mascotas: {len(self.mascotas)}")
        if self.empresas:
            print(f"  • Empresas: {len(self.empresas)}")




def parse_arguments():
    """Parsea los argumentos de línea de comandos"""
    parser = argparse.ArgumentParser(
        description='🔍 OSINT Dictionary Generator - Genera diccionarios para OSINT basados en información personal',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
📋 Ejemplos de uso:

  # Diccionario básico con nombre y apellido
  %(prog)s -n "Juan,Carlos" -a "Pérez,García" -o diccionario.txt
  
  # Con fecha de nacimiento y variaciones
  %(prog)s -n "María" -a "López" -f "15/03/1990" --variaciones-fechas -o dict.txt
  
  # Combinación completa con todas las opciones
  %(prog)s -n "Pedro,Pete" -a "Sánchez" -f "01/01/1985" -c "12345678" \\
           --apodo "Pedrito" --telefono "555-1234" --mascota "Rex" \\
           --variaciones-nombres --variaciones-fechas --combinaciones \\
           --transformaciones -o diccionario_completo.txt
  
  # Solo cédula y teléfono
  %(prog)s -c "1234567890" -t "555-9876,555-1111" -o contactos.txt

📝 Nota: Use comas (,) para separar múltiples valores en cada parámetro.
        """
    )
    
    # Argumento obligatorio: ruta de salida
    parser.add_argument(
        '-o', '--output',
        required=True,
        type=str,
        help='Ruta de salida para el archivo de diccionario (.txt)'
    )
    
    # === DATOS PERSONALES ===
    personal_group = parser.add_argument_group('👤 Datos Personales')
    
    personal_group.add_argument(
        '-n', '--nombre',
        type=str,
        help='Nombre(s) de la persona (separados por comas). Ej: "Juan,John,Juanito"'
    )
    
    personal_group.add_argument(
        '-a', '--apellido',
        type=str,
        help='Apellido(s) de la persona (separados por comas). Ej: "García,Pérez"'
    )
    
    personal_group.add_argument(
        '--apodo',
        type=str,
        help='Apodo(s) o alias (separados por comas). Ej: "Juancho,JGarcia"'
    )
    
    personal_group.add_argument(
        '-f', '--fecha-nacimiento',
        type=str,
        help='Fecha(s) de nacimiento en formato DD/MM/AAAA o DD-MM-AAAA (separadas por comas). Ej: "15/03/1990"'
    )
    
    # === DOCUMENTOS E IDENTIFICACIÓN ===
    docs_group = parser.add_argument_group('📄 Documentos e Identificación')
    
    docs_group.add_argument(
        '-c', '--cedula',
        type=str,
        help='Cédula/DNI/Documento de identidad (separados por comas). Ej: "12345678,V12345678"'
    )
    
    # === CONTACTO ===
    contact_group = parser.add_argument_group('📞 Información de Contacto')
    
    contact_group.add_argument(
        '-t', '--telefono',
        type=str,
        help='Número(s) de teléfono (separados por comas). Ej: "555-1234,04141234567"'
    )
    
    contact_group.add_argument(
        '-e', '--email',
        type=str,
        help='Dirección(es) de email (separadas por comas). Ej: "juan@example.com"'
    )
    
    contact_group.add_argument(
        '-d', '--direccion',
        type=str,
        help='Dirección(es) o ubicaciones relevantes (separadas por comas)'
    )
    
    # === INFORMACIÓN ADICIONAL ===
    additional_group = parser.add_argument_group('ℹ️  Información Adicional')
    
    additional_group.add_argument(
        '--empresa',
        type=str,
        help='Empresa(s) donde trabaja/trabajó (separadas por comas)'
    )
    
    additional_group.add_argument(
        '--mascota',
        type=str,
        help='Nombre(s) de mascota(s) (separados por comas). Común en contraseñas'
    )
    
    additional_group.add_argument(
        '-p', '--palabras',
        type=str,
        help='Palabras personalizadas adicionales (separadas por comas)'
    )
    
    # === OPCIONES DE GENERACIÓN ===
    generation_group = parser.add_argument_group('⚙️  Opciones de Generación')
    
    generation_group.add_argument(
        '--variaciones-nombres',
        action='store_true',
        help='Generar variaciones de nombres (combinaciones, iniciales, etc.)'
    )
    
    generation_group.add_argument(
        '--variaciones-fechas',
        action='store_true',
        help='Generar variaciones de fechas (diferentes formatos, año, etc.)'
    )
    
    generation_group.add_argument(
        '--combinaciones',
        action='store_true',
        help='Generar combinaciones entre datos (nombre+año, nombre+cedula, etc.)'
    )
    
    generation_group.add_argument(
        '--transformaciones',
        action='store_true',
        help='Aplicar transformaciones (mayúsculas, minúsculas, capitalize)'
    )
    
    generation_group.add_argument(
        '--simbolos',
        action='store_true',
        help='Agregar símbolos comunes al final (ej: palabra!, palabra@, palabra123, etc.)'
    )
    
    generation_group.add_argument(
        '--simbolos-modo',
        type=str,
        choices=['simple', 'common', 'extended', 'all'],
        default='common',
        help='Modo de generación de símbolos: simple (!, @, #), common (combinaciones comunes), extended (incluye números), all (todos)'
    )
    
    generation_group.add_argument(
        '--todo',
        action='store_true',
        help='Activar todas las opciones de generación (equivale a usar todas las flags anteriores)'
    )
    
    generation_group.add_argument(
        '--min-length',
        type=int,
        default=6,
        help='Longitud mínima de caracteres para las entradas (por defecto: 6)'
    )
    
    generation_group.add_argument(
        '--max-length',
        type=int,
        help='Longitud máxima de caracteres para las entradas (opcional)'
    )
    
    args = parser.parse_args()
    
    # Si --todo está activado, activar todas las opciones
    if args.todo:
        args.variaciones_nombres = True
        args.variaciones_fechas = True
        args.combinaciones = True
        args.transformaciones = True
        args.simbolos = True
    
    return args


def main():
    """Función principal"""
    args = parse_arguments()
    
    # Crear el generador
    generator = OSINTDictionaryGenerator(args)
    
    # Generar el diccionario
    generator.generate(args.output)


if __name__ == '__main__':
    main()
