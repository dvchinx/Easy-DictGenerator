"""
Generador especializado en transformaciones de texto
"""

from .base_generator import BaseGenerator


class TransformationGenerator(BaseGenerator):
    """Aplica transformaciones de texto a las entradas existentes"""
    
    def generate(self, entries):
        """
        Aplica transformaciones a las entradas proporcionadas
        
        Args:
            entries (set): Conjunto de entradas a transformar
            
        Returns:
            set: Conjunto de entradas transformadas
        """
        self.clear()
        
        for entry in entries:
            # Original
            self.entries.add(entry)
            
            # Minúsculas
            self.entries.add(entry.lower())
            
            # Mayúsculas
            self.entries.add(entry.upper())
            
            # Primera letra mayúscula
            self.entries.add(entry.capitalize())
            
            # Título (cada palabra con mayúscula)
            self.entries.add(entry.title())
            
            # Invertir mayúsculas/minúsculas
            self.entries.add(entry.swapcase())
            
            # Alternar mayúsculas (primera mayúscula, resto minúscula)
            if len(entry) > 1:
                self.entries.add(entry[0].upper() + entry[1:].lower())
        
        return self.entries
    
    def apply_leet_speak(self, entries):
        """
        Aplica transformaciones leet speak (1337 speak)
        
        Args:
            entries (set): Conjunto de entradas a transformar
            
        Returns:
            set: Conjunto de entradas con leet speak
        """
        leet_map = {
            'a': '4', 'A': '4',
            'e': '3', 'E': '3',
            'i': '1', 'I': '1',
            'o': '0', 'O': '0',
            's': '5', 'S': '5',
            't': '7', 'T': '7',
            'l': '1', 'L': '1',
            'g': '9', 'G': '9',
        }
        
        leet_entries = set()
        
        for entry in entries:
            # Transformación completa leet
            leet_full = ''.join(leet_map.get(char, char) for char in entry)
            leet_entries.add(leet_full)
            
            # Transformación parcial (solo vocales)
            leet_vowels = entry
            for vowel in ['a', 'e', 'i', 'o', 'A', 'E', 'I', 'O']:
                leet_vowels = leet_vowels.replace(vowel, leet_map.get(vowel, vowel))
            leet_entries.add(leet_vowels)
        
        self.entries.update(leet_entries)
        return self.entries
    
    def apply_common_substitutions(self, entries):
        """
        Aplica sustituciones comunes en contraseñas
        
        Args:
            entries (set): Conjunto de entradas a transformar
            
        Returns:
            set: Conjunto de entradas con sustituciones
        """
        substitutions = [
            ('a', '@'),
            ('s', '$'),
            ('o', '0'),
            ('i', '!'),
            ('e', '&'),
        ]
        
        for entry in entries:
            for old, new in substitutions:
                # Sustitución simple
                self.entries.add(entry.replace(old, new))
                self.entries.add(entry.replace(old.upper(), new))
        
        return self.entries
