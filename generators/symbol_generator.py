"""
Generador especializado en agregar símbolos a las entradas
"""

from .base_generator import BaseGenerator


class SymbolGenerator(BaseGenerator):
    """Genera variaciones agregando símbolos comunes al final de las entradas"""
    
    # Símbolos comunes usados en contraseñas
    COMMON_SYMBOLS = [
        '!', '@', '#', '$', '%', '^', '&', '*', 
        '.', ',', '?', '!', '_', '-', '+', '='
    ]
    
    # Combinaciones de símbolos populares
    SYMBOL_COMBINATIONS = [
        '!', '!!', '!!!', '@', '@@', '#', '##', '$', '$$',
        '*', '**', '.*', '.', '..', '...', 
        '!@', '!#', '@!', '#!', '$!', 
        '123', '1234', '12345',
        '!1', '!12', '!123',
        '@1', '@12', '@123',
        '#1', '#12',
        '$1', '$12',
        '?!', '!?',
        '_.', '._', '-_', '_-',
        '!@#', '@#$', '#$%',
    ]
    
    def generate(self, entries, mode='common'):
        """
        Genera variaciones agregando símbolos al final de las entradas
        
        Args:
            entries (set): Conjunto de entradas base
            mode (str): Modo de generación:
                - 'simple': Solo símbolos individuales
                - 'common': Símbolos y combinaciones comunes (por defecto)
                - 'extended': Incluye números al final también
                - 'all': Todas las variaciones posibles
            
        Returns:
            set: Conjunto de entradas con símbolos agregados
        """
        self.clear()
        
        # Mantener las entradas originales
        self.entries.update(entries)
        
        # Seleccionar qué símbolos usar según el modo
        if mode == 'simple':
            symbols = self.COMMON_SYMBOLS
        elif mode == 'common':
            symbols = self.SYMBOL_COMBINATIONS
        elif mode == 'extended':
            symbols = self.SYMBOL_COMBINATIONS + [str(i) for i in range(10)]
        elif mode == 'all':
            symbols = self.SYMBOL_COMBINATIONS + self.COMMON_SYMBOLS + [str(i) for i in range(100)]
        else:
            symbols = self.SYMBOL_COMBINATIONS
        
        # Agregar símbolos a cada entrada
        for entry in entries:
            for symbol in symbols:
                self.entries.add(f"{entry}{symbol}")
        
        return self.entries
    
    def generate_with_numbers(self, entries, max_number=99):
        """
        Genera variaciones agregando números al final
        
        Args:
            entries (set): Conjunto de entradas base
            max_number (int): Número máximo a agregar (por defecto 99)
            
        Returns:
            set: Conjunto de entradas con números agregados
        """
        for entry in entries:
            # Números comunes (0-9)
            for i in range(10):
                self.entries.add(f"{entry}{i}")
            
            # Años comunes (si max_number es mayor)
            if max_number >= 99:
                common_years = [
                    '1990', '1991', '1992', '1993', '1994', '1995',
                    '1996', '1997', '1998', '1999', '2000', '2001',
                    '2002', '2003', '2004', '2005',
                    '00', '01', '02', '90', '91', '92', '93', '94', '95',
                    '96', '97', '98', '99'
                ]
                for year in common_years:
                    self.entries.add(f"{entry}{year}")
            
            # Números de 10 a max_number
            if max_number >= 10:
                for i in range(10, min(max_number + 1, 100)):
                    self.entries.add(f"{entry}{i}")
        
        return self.entries
    
    def generate_prefix_symbols(self, entries, mode='common'):
        """
        Genera variaciones agregando símbolos al inicio de las entradas
        
        Args:
            entries (set): Conjunto de entradas base
            mode (str): Modo de generación (simple, common, extended, all)
            
        Returns:
            set: Conjunto de entradas con símbolos al inicio
        """
        # Seleccionar símbolos según el modo
        if mode == 'simple':
            symbols = ['@', '#', '$', '_', '-']
        elif mode == 'common':
            symbols = ['@', '#', '$', '_', '-', '.']
        else:
            symbols = self.COMMON_SYMBOLS
        
        for entry in entries:
            for symbol in symbols:
                self.entries.add(f"{symbol}{entry}")
        
        return self.entries
    
    def generate_surrounding_symbols(self, entries):
        """
        Genera variaciones rodeando las entradas con símbolos
        
        Args:
            entries (set): Conjunto de entradas base
            
        Returns:
            set: Conjunto de entradas rodeadas por símbolos
        """
        surrounding_pairs = [
            ('[', ']'), ('{', '}'), ('(', ')'),
            ('<', '>'), ('_', '_'), ('-', '-'),
            ('*', '*'), ('.', '.'), ('!', '!'),
        ]
        
        for entry in entries:
            for start, end in surrounding_pairs:
                self.entries.add(f"{start}{entry}{end}")
        
        return self.entries
