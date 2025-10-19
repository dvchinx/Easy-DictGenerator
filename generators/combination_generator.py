"""
Generador especializado en combinaciones entre diferentes tipos de datos
"""

from .base_generator import BaseGenerator


class CombinationGenerator(BaseGenerator):
    """Genera combinaciones entre diferentes tipos de información"""
    
    def generate(self, nombres=None, apodos=None, apellidos=None, fechas=None, 
                 cedulas=None, mascotas=None, empresas=None, palabras=None):
        """
        Genera combinaciones entre diferentes datos
        
        Args:
            nombres (list): Lista de nombres
            apodos (list): Lista de apodos
            apellidos (list): Lista de apellidos
            fechas (list): Lista de objetos datetime
            cedulas (list): Lista de cédulas
            mascotas (list): Lista de mascotas
            empresas (list): Lista de empresas
            palabras (list): Lista de palabras personalizadas
            
        Returns:
            set: Conjunto de entradas generadas
        """
        self.clear()
        
        # Inicializar listas vacías para valores None
        nombres = nombres or []
        apodos = apodos or []
        apellidos = apellidos or []
        fechas = fechas or []
        cedulas = cedulas or []
        mascotas = mascotas or []
        empresas = empresas or []
        palabras = palabras or []
        
        # Combinar todos los "nombres" posibles
        all_names = nombres + apodos
        
        # Nombres + Fechas
        self._combine_with_dates(all_names, fechas)
        
        # Nombres + Cédulas (completas y parciales)
        self._combine_with_documents(all_names, cedulas)
        
        # Apellidos + Cédulas (completas y parciales)
        self._combine_with_documents(apellidos, cedulas)
        
        # Iniciales (Nombre + Apellido) + Cédula completa
        self._combine_initials_with_documents(nombres, apellidos, cedulas)
        
        # Mascotas + Fechas
        self._combine_with_dates(mascotas, fechas)
        
        # Empresas + Fechas
        self._combine_with_dates(empresas, fechas)
        
        # Apellidos + Fechas
        self._combine_with_dates(apellidos, fechas)
        
        # Palabras personalizadas + Fechas
        self._combine_with_dates(palabras, fechas)
        
        # Palabras personalizadas + Cédulas
        self._combine_with_documents(palabras, cedulas)
        
        # Nombres completos + palabras
        self._combine_names_with_words(all_names, palabras)
        
        # Apellidos + palabras
        self._combine_names_with_words(apellidos, palabras)
        
        return self.entries
    
    def _combine_with_dates(self, words, fechas):
        """
        Combina palabras con fechas
        
        Args:
            words (list): Lista de palabras
            fechas (list): Lista de objetos datetime
        """
        for word in words:
            for date in fechas:
                year = str(date.year)
                year_short = year[2:]
                day = str(date.day).zfill(2)
                month = str(date.month).zfill(2)
                
                # Palabra + año completo
                self.entries.add(f"{word}{year}")
                self.entries.add(f"{word}.{year}")
                self.entries.add(f"{word}_{year}")
                self.entries.add(f"{word}-{year}")
                
                # Palabra + año corto
                self.entries.add(f"{word}{year_short}")
                self.entries.add(f"{word}.{year_short}")
                self.entries.add(f"{word}_{year_short}")
                
                # Palabra + día/mes
                self.entries.add(f"{word}{day}{month}")
                self.entries.add(f"{word}{day}{month}{year_short}")
                
                # Año + palabra
                self.entries.add(f"{year}{word}")
                self.entries.add(f"{year_short}{word}")
    
    def _combine_with_documents(self, words, cedulas):
        """
        Combina palabras con documentos (cédula completa y partes)
        
        Args:
            words (list): Lista de palabras
            cedulas (list): Lista de cédulas
        """
        for word in words:
            for cedula in cedulas:
                # Solo números de la cédula
                only_numbers = ''.join(filter(str.isdigit, cedula))
                
                # === CÉDULA COMPLETA ===
                # Nombre + cédula completa
                self.entries.add(f"{word}{cedula}")  # Con formato original (ej: JuanV12345678)
                self.entries.add(f"{word}{only_numbers}")  # Solo números (ej: Juan12345678)
                self.entries.add(f"{word}.{cedula}")
                self.entries.add(f"{word}_{cedula}")
                self.entries.add(f"{word}-{cedula}")
                self.entries.add(f"{word}.{only_numbers}")
                self.entries.add(f"{word}_{only_numbers}")
                self.entries.add(f"{word}-{only_numbers}")
                
                # Cédula + nombre (al revés)
                self.entries.add(f"{cedula}{word}")  # Con formato original (ej: V12345678Juan)
                self.entries.add(f"{only_numbers}{word}")  # Solo números (ej: 12345678Juan)
                self.entries.add(f"{cedula}.{word}")
                self.entries.add(f"{cedula}_{word}")
                self.entries.add(f"{cedula}-{word}")
                self.entries.add(f"{only_numbers}.{word}")
                self.entries.add(f"{only_numbers}_{word}")
                self.entries.add(f"{only_numbers}-{word}")
                
                # === PARTES DE LA CÉDULA ===
                # Últimos 4 dígitos
                if len(only_numbers) >= 4:
                    last4 = only_numbers[-4:]
                    self.entries.add(f"{word}{last4}")
                    self.entries.add(f"{word}.{last4}")
                    self.entries.add(f"{word}_{last4}")
                    self.entries.add(f"{word}-{last4}")
                    self.entries.add(f"{last4}{word}")
                
                # Últimos 6 dígitos
                if len(only_numbers) >= 6:
                    last6 = only_numbers[-6:]
                    self.entries.add(f"{word}{last6}")
                    self.entries.add(f"{last6}{word}")
                
                # Últimos 3 dígitos
                if len(only_numbers) >= 3:
                    last3 = only_numbers[-3:]
                    self.entries.add(f"{word}{last3}")
                
                # Últimos 2 dígitos
                if len(only_numbers) >= 2:
                    last2 = only_numbers[-2:]
                    self.entries.add(f"{word}{last2}")
    
    def _combine_names_with_words(self, names, palabras):
        """
        Combina nombres con palabras personalizadas
        
        Args:
            names (list): Lista de nombres
            palabras (list): Lista de palabras
        """
        for name in names:
            for palabra in palabras:
                self.entries.add(f"{name}{palabra}")
                self.entries.add(f"{name}.{palabra}")
                self.entries.add(f"{name}_{palabra}")
                self.entries.add(f"{palabra}{name}")
                self.entries.add(f"{palabra}.{name}")
                self.entries.add(f"{palabra}_{name}")
    
    def _combine_initials_with_documents(self, nombres, apellidos, cedulas):
        """
        Combina iniciales de nombre y apellido con cédula completa
        Genera patrones como: JC1234567890, J.C.1234567890, etc.
        
        Args:
            nombres (list): Lista de nombres
            apellidos (list): Lista de apellidos
            cedulas (list): Lista de cédulas
        """
        for nombre in nombres:
            for apellido in apellidos:
                # Obtener iniciales (primera letra)
                if nombre and apellido:
                    inicial_nombre = nombre[0].upper()
                    inicial_apellido = apellido[0].upper()
                    
                    for cedula in cedulas:
                        # Solo números de la cédula
                        only_numbers = ''.join(filter(str.isdigit, cedula))
                        
                        # Iniciales + cédula completa (formato original)
                        self.entries.add(f"{inicial_nombre}{inicial_apellido}{cedula}")
                        self.entries.add(f"{inicial_nombre}{inicial_apellido}{only_numbers}")
                        
                        # Iniciales con punto + cédula
                        self.entries.add(f"{inicial_nombre}.{inicial_apellido}.{cedula}")
                        self.entries.add(f"{inicial_nombre}.{inicial_apellido}.{only_numbers}")
                        self.entries.add(f"{inicial_nombre}.{inicial_apellido}{cedula}")
                        self.entries.add(f"{inicial_nombre}.{inicial_apellido}{only_numbers}")
                        
                        # Iniciales con guión bajo + cédula
                        self.entries.add(f"{inicial_nombre}_{inicial_apellido}_{cedula}")
                        self.entries.add(f"{inicial_nombre}_{inicial_apellido}_{only_numbers}")
                        self.entries.add(f"{inicial_nombre}_{inicial_apellido}{cedula}")
                        self.entries.add(f"{inicial_nombre}_{inicial_apellido}{only_numbers}")
                        
                        # Iniciales con guión + cédula
                        self.entries.add(f"{inicial_nombre}-{inicial_apellido}-{cedula}")
                        self.entries.add(f"{inicial_nombre}-{inicial_apellido}-{only_numbers}")
                        self.entries.add(f"{inicial_nombre}-{inicial_apellido}{cedula}")
                        self.entries.add(f"{inicial_nombre}-{inicial_apellido}{only_numbers}")
                        
                        # Iniciales minúsculas + cédula
                        inicial_nombre_lower = nombre[0].lower()
                        inicial_apellido_lower = apellido[0].lower()
                        self.entries.add(f"{inicial_nombre_lower}{inicial_apellido_lower}{cedula}")
                        self.entries.add(f"{inicial_nombre_lower}{inicial_apellido_lower}{only_numbers}")
                        self.entries.add(f"{inicial_nombre_lower}.{inicial_apellido_lower}.{cedula}")
                        self.entries.add(f"{inicial_nombre_lower}.{inicial_apellido_lower}.{only_numbers}")
