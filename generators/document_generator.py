"""
Generador especializado en documentos de identidad
"""

from .base_generator import BaseGenerator


class DocumentGenerator(BaseGenerator):
    """Genera variaciones de documentos de identidad (cédulas, DNI, etc.)"""
    
    def generate(self, cedulas=None, variaciones=False):
        """
        Genera entradas basadas en documentos de identidad
        
        Args:
            cedulas (list): Lista de números de documentos
            variaciones (bool): Si debe generar variaciones
            
        Returns:
            set: Conjunto de entradas generadas
        """
        self.clear()
        
        if not cedulas:
            return self.entries
        
        # Agregar cédulas básicas
        self.entries.update(cedulas)
        
        if variaciones:
            self._generate_document_variations(cedulas)
        
        return self.entries
    
    def _generate_document_variations(self, cedulas):
        """
        Genera variaciones de documentos
        
        Args:
            cedulas (list): Lista de documentos
        """
        for cedula in cedulas:
            # Últimos 4 dígitos
            if len(cedula) >= 4:
                self.entries.add(cedula[-4:])
            
            # Últimos 6 dígitos
            if len(cedula) >= 6:
                self.entries.add(cedula[-6:])
            
            # Primeros 4 dígitos
            if len(cedula) >= 4:
                self.entries.add(cedula[:4])
            
            # Sin caracteres especiales (solo números)
            only_numbers = ''.join(filter(str.isdigit, cedula))
            if only_numbers:
                self.entries.add(only_numbers)
    
    def get_last_digits(self, cedulas, n=4):
        """
        Obtiene los últimos n dígitos de las cédulas
        
        Args:
            cedulas (list): Lista de cédulas
            n (int): Número de dígitos a extraer
            
        Returns:
            list: Lista con los últimos n dígitos
        """
        result = []
        for cedula in (cedulas or []):
            if len(cedula) >= n:
                result.append(cedula[-n:])
        return result
