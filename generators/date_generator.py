"""
Generador especializado en fechas de nacimiento
"""

from datetime import datetime
from .base_generator import BaseGenerator


class DateGenerator(BaseGenerator):
    """Genera variaciones de fechas de nacimiento"""
    
    def generate(self, fechas_str=None, variaciones=False):
        """
        Genera entradas basadas en fechas
        
        Args:
            fechas_str (list): Lista de fechas en formato string
            variaciones (bool): Si debe generar variaciones
            
        Returns:
            set: Conjunto de entradas generadas
        """
        self.clear()
        
        if not fechas_str:
            return self.entries
        
        # Parsear fechas
        fechas = self._parse_dates(fechas_str)
        
        if variaciones:
            self._generate_date_variations(fechas)
        else:
            # Solo agregar las fechas básicas
            for fecha_str in fechas_str:
                self.entries.add(fecha_str)
        
        return self.entries
    
    def _parse_dates(self, date_strings):
        """
        Parsea fechas en formato DD/MM/AAAA o DD-MM-AAAA
        
        Args:
            date_strings (list): Lista de strings de fechas
            
        Returns:
            list: Lista de objetos datetime
        """
        dates = []
        
        for date_str in date_strings:
            try:
                # Intentar con /
                if '/' in date_str:
                    date_obj = datetime.strptime(date_str, '%d/%m/%Y')
                # Intentar con -
                elif '-' in date_str:
                    date_obj = datetime.strptime(date_str, '%d-%m-%Y')
                else:
                    continue
                dates.append(date_obj)
            except ValueError:
                print(f"⚠ Advertencia: Fecha inválida '{date_str}' (use DD/MM/AAAA o DD-MM-AAAA)")
        
        return dates
    
    def _generate_date_variations(self, fechas):
        """
        Genera diferentes formatos de fecha
        
        Args:
            fechas (list): Lista de objetos datetime
        """
        for date in fechas:
            day = str(date.day).zfill(2)
            month = str(date.month).zfill(2)
            year = str(date.year)
            year_short = year[2:]
            
            # Formatos numéricos
            self.entries.add(f"{day}{month}{year}")      # 01011990
            self.entries.add(f"{day}{month}{year_short}") # 010190
            self.entries.add(f"{year}{month}{day}")      # 19900101
            self.entries.add(f"{year_short}{month}{day}") # 900101
            
            # Formatos con separadores
            self.entries.add(f"{day}/{month}/{year}")     # 01/01/1990
            self.entries.add(f"{day}-{month}-{year}")     # 01-01-1990
            self.entries.add(f"{year}-{month}-{day}")     # 1990-01-01
            
            # Solo año
            self.entries.add(year)
            self.entries.add(year_short)
            
            # Solo día y mes
            self.entries.add(f"{day}{month}")
            self.entries.add(f"{month}{day}")
    
    def get_parsed_dates(self, fechas_str):
        """
        Obtiene las fechas parseadas para usar en otros generadores
        
        Args:
            fechas_str (list): Lista de fechas en string
            
        Returns:
            list: Lista de objetos datetime
        """
        return self._parse_dates(fechas_str or [])
