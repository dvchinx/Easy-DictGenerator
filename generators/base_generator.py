"""
Clase base para todos los generadores
"""

from abc import ABC, abstractmethod

class BaseGenerator(ABC):
    """Clase base abstracta para generadores de diccionarios"""
    
    def __init__(self):
        """Inicializa el generador base"""
        self.entries = set()
    
    @abstractmethod
    def generate(self, **kwargs):
        """
        Método abstracto que cada generador debe implementar
        
        Returns:
            set: Conjunto de entradas generadas
        """
        pass
    
    def _parse_list(self, value):
        """
        Convierte una cadena separada por comas en lista
        
        Args:
            value (str): Cadena con valores separados por comas
            
        Returns:
            list: Lista de valores individuales
        """
        if not value:
            return []
        return [item.strip() for item in value.split(',') if item.strip()]
    
    def get_entries(self):
        """
        Obtiene las entradas generadas
        
        Returns:
            set: Conjunto de entradas
        """
        return self.entries
    
    def clear(self):
        """Limpia las entradas generadas"""
        self.entries.clear()
