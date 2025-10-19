"""
Generador especializado en nombres y apellidos
"""

from .base_generator import BaseGenerator


class NameGenerator(BaseGenerator):
    """Genera variaciones de nombres y apellidos"""
    
    def generate(self, nombres=None, apellidos=None, apodos=None, variaciones=False):
        """
        Genera entradas basadas en nombres, apellidos y apodos
        
        Args:
            nombres (list): Lista de nombres
            apellidos (list): Lista de apellidos
            apodos (list): Lista de apodos
            variaciones (bool): Si debe generar variaciones
            
        Returns:
            set: Conjunto de entradas generadas
        """
        self.clear()
        
        nombres = nombres or []
        apellidos = apellidos or []
        apodos = apodos or []
        
        # Agregar nombres, apellidos y apodos básicos
        self.entries.update(nombres)
        self.entries.update(apellidos)
        self.entries.update(apodos)
        
        # Generar variaciones si está habilitado
        if variaciones:
            self._generate_name_variations(nombres, apellidos, apodos)
        
        return self.entries
    
    def _generate_name_variations(self, nombres, apellidos, apodos):
        """
        Genera variaciones de combinaciones de nombres
        
        Args:
            nombres (list): Lista de nombres
            apellidos (list): Lista de apellidos
            apodos (list): Lista de apodos
        """
        # Combinaciones nombre + apellido
        for nombre in nombres:
            for apellido in apellidos:
                # Diferentes separadores
                self.entries.add(f"{nombre}{apellido}")
                self.entries.add(f"{nombre}.{apellido}")
                self.entries.add(f"{nombre}_{apellido}")
                self.entries.add(f"{nombre}-{apellido}")
                
                # Apellido + nombre
                self.entries.add(f"{apellido}{nombre}")
                self.entries.add(f"{apellido}.{nombre}")
                self.entries.add(f"{apellido}_{nombre}")
                
                # Iniciales
                if nombre and apellido:
                    self.entries.add(f"{nombre[0]}{apellido}")
                    self.entries.add(f"{nombre}{apellido[0]}")
                    self.entries.add(f"{nombre[0]}.{apellido}")
                    self.entries.add(f"{nombre[0]}{apellido[0]}")
        
        # Combinaciones apodo + apellido
        for apodo in apodos:
            for apellido in apellidos:
                self.entries.add(f"{apodo}{apellido}")
                self.entries.add(f"{apodo}.{apellido}")
                self.entries.add(f"{apodo}_{apellido}")
                self.entries.add(f"{apodo}-{apellido}")
        
        # Combinaciones nombre + apodo
        for nombre in nombres:
            for apodo in apodos:
                self.entries.add(f"{nombre}{apodo}")
                self.entries.add(f"{apodo}{nombre}")
