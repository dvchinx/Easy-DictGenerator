"""
Generador especializado en información de contacto
"""

from .base_generator import BaseGenerator


class ContactGenerator(BaseGenerator):
    """Genera entradas basadas en información de contacto"""
    
    def generate(self, telefonos=None, emails=None, direcciones=None, variaciones=False):
        """
        Genera entradas basadas en datos de contacto
        
        Args:
            telefonos (list): Lista de números de teléfono
            emails (list): Lista de emails
            direcciones (list): Lista de direcciones
            variaciones (bool): Si debe generar variaciones
            
        Returns:
            set: Conjunto de entradas generadas
        """
        self.clear()
        
        telefonos = telefonos or []
        emails = emails or []
        direcciones = direcciones or []
        
        # Agregar datos básicos
        self.entries.update(telefonos)
        self.entries.update(emails)
        self.entries.update(direcciones)
        
        if variaciones:
            self._generate_phone_variations(telefonos)
            self._generate_email_variations(emails)
            self._generate_address_variations(direcciones)
        
        return self.entries
    
    def _generate_phone_variations(self, telefonos):
        """
        Genera variaciones de números de teléfono
        
        Args:
            telefonos (list): Lista de teléfonos
        """
        for telefono in telefonos:
            # Solo números (sin guiones, espacios, etc.)
            only_numbers = ''.join(filter(str.isdigit, telefono))
            if only_numbers:
                self.entries.add(only_numbers)
            
            # Últimos 4 dígitos
            if len(only_numbers) >= 4:
                self.entries.add(only_numbers[-4:])
            
            # Últimos 7 dígitos
            if len(only_numbers) >= 7:
                self.entries.add(only_numbers[-7:])
    
    def _generate_email_variations(self, emails):
        """
        Genera variaciones de emails
        
        Args:
            emails (list): Lista de emails
        """
        for email in emails:
            # Extraer usuario (antes del @)
            if '@' in email:
                username = email.split('@')[0]
                self.entries.add(username)
                
                # Usuario sin puntos ni guiones
                clean_username = username.replace('.', '').replace('-', '').replace('_', '')
                self.entries.add(clean_username)
                
                # Dominio
                domain = email.split('@')[1] if '@' in email else ''
                if domain:
                    # Nombre del dominio sin extensión
                    domain_name = domain.split('.')[0]
                    self.entries.add(domain_name)
    
    def _generate_address_variations(self, direcciones):
        """
        Genera variaciones de direcciones
        
        Args:
            direcciones (list): Lista de direcciones
        """
        for direccion in direcciones:
            # Dividir por espacios, comas, etc.
            parts = direccion.replace(',', ' ').replace('.', ' ').split()
            
            # Agregar cada parte individual
            for part in parts:
                if len(part) > 2:  # Evitar palabras muy cortas
                    self.entries.add(part)
            
            # Agregar dirección sin espacios
            no_spaces = direccion.replace(' ', '').replace(',', '').replace('.', '')
            if no_spaces:
                self.entries.add(no_spaces)
