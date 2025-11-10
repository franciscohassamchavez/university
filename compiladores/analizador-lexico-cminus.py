import ply.lex as lex

tokens = [
    'ADD_ASSIGN',
    'SUB_ASSIGN',
    'MUL_ASSIGN',
    'DIV_ASSIGN',
    'INCREMENTO',
    'DECREMENTO',
    'IGUAL',
    'SUMA',
    'RESTA',
    'MULT',
    'INTERR',
    'DIAGINV',
    'PORCENT',
    'DOSPUNT',
    'COMA',
    'PUNTOCOMA',
    'MENORIGU',
    'MENOR',
    'MAYOR',
    'MAYORIGU',
    'IGUALIGUAL',
    'DIF',
    'PARIZQ',
    'PARDER',
    'CORIZQ',
    'CORDER',
    'LLAIZQ',
    'LLAVDER',
    'OUTPUT',
    'INPUT',
    'ID',
    'ENTERO',
    'DECIMAL',
    'NUMMAL',
    'COMILLADOB'
]

reservadas = {
    'static': 'STATIC',
    'int': 'INT',
    'char': 'CHAR',
    'bool': 'BOOL',
    'float': 'FLOAT',
    'if': 'IF',
    'then': 'THEN',
    'else': 'ELSE',
    'while': 'WHILE',
    'do': 'DO',
    'for': 'FOR',
    'to': 'TO',
    'by': 'BY',
    'return': 'RETURN',
    'break': 'BREAK',
    'or': 'OR',
    'and': 'AND',
    'not': 'NOT',
    'true': 'TRUE',
    'false': 'FALSE'
}

line_counter = 1

tokens = tokens + list(reservadas.values())

t_ignore = ' \t'

t_ADD_ASSIGN = r'\+='
t_SUB_ASSIGN = r'-='
t_MUL_ASSIGN = r'\*='
t_DIV_ASSIGN = r'/='
t_INCREMENTO = r'\+\+'
t_DECREMENTO = r'--'
t_IGUAL = r'='
t_SUMA = r'\+'
t_RESTA = r'[-]'
t_MULT = r'\*'
t_INTERR = r'\?'
t_DIAGINV = r'/'
t_PORCENT = r'%'
t_DOSPUNT = r':'
t_COMA = r','
t_PUNTOCOMA = r';'
t_MENORIGU = r'<='
t_MENOR = r'<'
t_MAYOR = r'>'
t_MAYORIGU = r'>='
t_IGUALIGUAL = r'=='
t_DIF = r'!='
t_PARIZQ = r'\('
t_PARDER = r'\)'
t_CORIZQ = r'\['
t_CORDER = r'\]'
t_LLAIZQ = r'\{'
t_LLAVDER = r'\}'
t_OUTPUT = r':>:'
t_INPUT = r':<:'
t_COMILLADOB = r'"'

def t_NUMMAL(t):
    r'\.\d+|(\d+\.)|(\d+\.\d+)'
    global line_counter
    print(f"ERROR LEXICO: Número no válido '{t.value}' en la Línea {line_counter}")
    t.lexer.skip(1)

def t_newline(t):
    r'\n+'
    global line_counter  # Acceder a la variable de contador de líneas global
    line_counter += t.value.count('\n')  # Incrementar el contador en función del número de saltos de línea
    
def t_ID(t):
    r'[a-zA-Z_][a-zA-Z_0-9]*'
    t.type = reservadas.get(t.value, 'ID')
    return t

def t_ID_MAL(t):
    r'[0-9][a-zA-Z_][a-zA-Z_0-9]*'
    global line_counter  # Acceder a la variable de contador de líneas global
    print(f"ERROR LEXICO: Identificador mal construido, Línea {line_counter}: {t.value}")
    t.lexer.skip(1)
    

def t_COMENTARIO_UNA_LINEA(t):
    r'\/\/.*'
    pass  # No toma en cuenta los comentarios de una sola línea

def t_COMENTARIO_MULTILINEA(t):
    r'/\*(.|\n)*?\*/'
    pass  # No toma en cuenta los comentarios multilinea

def t_DECIMAL(t):
    r'\d+\.\d+'
    try:
        t.value = float(t.value)
    except ValueError:
        print(f"ERROR LEXICO: Decimal mal construido, Línea {t.lineno}")
        t.value = 0
    return t

def t_ENTERO(t):
    r'\d+'
    try:
        int_value = int(t.value)
        if int_value > 2147483647:  # Límite superior para enteros de 32 bits
            print(f"ERROR LEXICO: Número entero que sobrepasa el límite, Línea {t.lineno}")
            t.value = 0
        else:
            t.value = int_value
    except ValueError:
        print(f"ERROR LEXICO: Entero mal construido, Línea {t.lineno}")
        t.value = 0
    return t

def t_error(t):
    global line_counter
    print(f"ERROR LEXICO: Caracter no válido '{t.value[0]}' en la Línea {line_counter}")
    t.lexer.skip(1)
    
lexer = lex.lex()

documento_entrada = "test.c"

documento_salida = "tokens.txt"

with open(documento_entrada, "r", encoding="utf8", errors='ignore') as input_file, open(documento_salida, "w") as output_file:
    input_text = input_file.read()
    lexer.input(input_text)
    while True:
        token = lexer.token()
        if not token:
            break
        tok = token.value
        
        output_file.write(str(tok) + " ----> " +" Token es de tipo: " + token.type + "\n")
