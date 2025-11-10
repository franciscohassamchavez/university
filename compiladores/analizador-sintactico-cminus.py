import ply.lex as lex
import ply.yacc as yacc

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
    'LLADER',
    'OUTPUT',
    'INPUT',
    'ID',
    'ENTERO',
    'DECIMAL',
    'NUMMAL',
    'STRING',
]

reservadas = {
    'static': 'STATIC',
    'int': 'INT',
    'float': 'FLOAT',
    'char': 'CHAR',
    'bool': 'BOOL',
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
# Llevar un seguimiento del número de líneas
#se está actualizando la variable tokens agregando a ella una lista que contiene los valores
# de todas las claves en el diccionario
tokens = tokens + list(reservadas.values())

# Se están ignorando los espacios en blanco (' ') y las tabulaciones ('\t'). 
t_ignore = ' \t\n\r'

t_ADD_ASSIGN = r'\+='
t_SUB_ASSIGN = r'-='
t_MUL_ASSIGN = r'\*='
t_DIV_ASSIGN = r'/='
t_INCREMENTO = r'\+\+'
t_DECREMENTO = r'--'
t_IGUAL = r'='
t_SUMA = r'\+'
t_RESTA = r'-'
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
t_LLADER = r'\}'
t_OUTPUT = r':>:'
t_INPUT = r':<:'

# Llevar un seguimiento del número de líneas en el texto de entrada, incrementando 
#t.lineno cada vez que se encuentra uno o más caracteres de salto de línea.
def t_STRING(t):
    r'\"([^\\\"]|\\.)*\"'
    print(f"STRING , Línea {t.lexer.lineno}: CADENAS PASANDO MAS ADELANTE : {t.value}")
    return t

def t_CHAR(t):
    r'\'([^\\\"]|\\.)\''
    return t

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)
 
def t_ID(t):
    r'[a-zA-Z_][a-zA-Z_0-9]*'
    t.type = reservadas.get(t.value, 'ID')# Busca si el valor del identificador (t.value) 
    #se encuentra en el diccionario reservadas. Si el valor del identificador coincide con alguna palabra reservada
    return t#: Esta línea devuelve el token t con su tipo actualizado

def t_ID_MAL(t):
    r'[0-9][a-zA-Z_][a-zA-Z_0-9]*'
    print(f"ERROR LEXICO: Identificador mal construido, Línea {t.lineno}: {t.value}")
    t.lexer.skip(1)# Debe omitir el token actual (en este caso, el identificador 
                   #mal construido) y continuar analizando el texto de entrada
    

def t_COMENTARIO_UNA_LINEA(t):
    r'\/\/.*' # Comentarios de una sola línea en el código fuente
    pass  # No toma en cuenta los comentarios de una sola línea, la función no realizará ninguna acción 
    #particular cuando se encuentre un comentario de una sola línea

def t_COMENTARIO_MULTILINEA(t):
    r'/\*(.|\n)*?\*/'
    t.lexer.lineno += t.value.count('\n')

    r'/\*(.|\n)*?\*/'# Denota /* inicio de varias lineas,coincide con cualquier carácter 
                     #excepto un salto de línea o coincide con un salto de línea, intentará coincidir con la menor cantidad posible de caracteres. 
                     #*/ fin de varias lineas,
    pass  # No toma en cuenta los comentarios multilinea, 
    #no realizará ninguna acción particular cuando se encuentre un comentario de varias líneas. 

def t_DECIMAL(t):
    r'\d+\.\d+' # Patrón de un número decimal
    try:
        t.value = float(t.value) # Si el valor coincidente puede ser convertido correctamente en un número decimal,
        #entonces t.value se establece en ese valor decimal.
    except ValueError: # Se imprime un mensaje de error léxico que indica que el decimal está mal construido
        print(f"ERROR LEXICO: Decimal mal construido, Línea {t.lineno}")
        t.value = 0 # Si ocurre un error con la conversion y no se quede vacio t.value entonces 
        #garantizar que t.value siempre tenga un valor, se establece t.value = 0 en el bloque except. 
    return t # Devuelve el token t con su tipo y valor actualizados,
    
def t_NUMMAL(t):
    r'\.\d+|(\d+\.)'# Dos casos de numeros decimales mal escritos 
    print(f"ERROR LEXICO: Número no válido '{t.value}' en la Línea {t.lineno}")
    t.lexer.skip(1)# Omitir el token actual 

def t_ENTERO(t):
    r'\d+'
    try:
        int_value = int(t.value)# Convertir el valor coincidente en un número entero
        if int_value > 2147483647:  # Límite superior para enteros de 32 bits
            print(f"ERROR LEXICO: Número entero que sobrepasa el límite, Línea {t.lineno}")
            t.value = 0
        else:
            t.value = int_value # Si el número entero está dentro del rango permitido, se asigna ese valor a t.value
    except ValueError: # Si el valor coincidente no es un número entero válido, se indica que el número entero está mal construido 
        print(f"ERROR LEXICO: Entero mal construido, Línea {t.lineno}")
        t.value = 0 # Se le asigna el valor de 0 por default
    return t# Regresa el token actualizado

def t_error(t):# Se ejecuta cuando se encuentra un token que no coincide con ningún patrón definido en las funciones de acción anteriores.
    print(f"ERROR LEXICO: Caracter no válido '{t.value[0]}' en la Línea {t.lineno}")
    t.lexer.skip(1)# Omitir el token no válido (carácter no válido) 


lexer = lex.lex()



# Reglas Gramaticales

def p_program(p):
    '''program : declList'''

def p_declList(p):
    '''declList : declList decl
                | decl'''

def p_decl(p):
    '''decl : varDecl
            | funDecl'''

def p_varDecl(p):
    '''varDecl : typeSpec varDeclList PUNTOCOMA'''

def p_scopedVarDecl(p):
    '''scopedVarDecl : STATIC typeSpec varDeclList PUNTOCOMA 
                     | typeSpec varDeclList PUNTOCOMA'''

def p_varDeclList(p):
    '''varDeclList : varDeclList COMA varDeclInit
                   | varDeclInit'''

def p_varDeclInit(p):
    '''varDeclInit : varDeclId
                   | varDeclId DOSPUNT simpleExp'''

def p_varDeclId(p):
    '''varDeclId : ID 
                 | ID CORIZQ ENTERO CORDER'''


def p_typeSpec(p):
    '''typeSpec : INT
                | BOOL
                | CHAR
                | FLOAT'''


def p_funDecl(p):
    '''funDecl : typeSpec ID PARIZQ parms PARDER stmt
               | ID PARIZQ parms PARDER stmt'''

def p_empty(p):
    '''empty : '''
    pass

def p_parms(p):
    '''parms : parmList
             | empty'''

def p_parmList(p):
    '''parmList : parmList PUNTOCOMA parmTypeList
                | parmTypeList'''

def p_parmTypeList(p):
    '''parmTypeList : typeSpec parmIdList'''


def p_parmIdList(p):
    '''parmIdList : parmIdList COMA parmId
                  | parmId'''

def p_parmId(p):
    '''parmId : ID
              | ID CORIZQ CORDER'''

def p_stmt(p):
    '''stmt : expStmt
            | compoundStmt
            | selectStmt
            | iterStmt
            | returnStmt
            | breakStmt'''

def p_expStmt(p):
    '''expStmt : exp PUNTOCOMA
               | PUNTOCOMA'''

def p_compoundStmt(p):
    '''compoundStmt : LLAIZQ localDecls stmtList LLADER'''

def p_localDecls(p):
    '''localDecls : localDecls scopedVarDecl
                  | empty'''

def p_stmtList(p):
    '''stmtList : stmtList stmt
                | empty'''

def p_selectStmt(p):
    '''selectStmt : IF simpleExp THEN stmt
                  | IF simpleExp THEN stmt ELSE stmt'''

def p_iterStmt(p):
    '''iterStmt : WHILE simpleExp DO stmt
                | FOR ID IGUAL iterRange DO stmt'''

def p_iterRange(p):
    '''iterRange : simpleExp TO simpleExp
                 | simpleExp TO simpleExp BY simpleExp'''

def p_returnStmt(p):
    '''returnStmt : RETURN PUNTOCOMA
                  | RETURN exp PUNTOCOMA'''

def p_breakStmt(p):
    '''breakStmt : BREAK PUNTOCOMA'''

def p_exp(p):
    '''exp : mutable IGUAL exp
           | mutable ADD_ASSIGN exp
           | mutable SUB_ASSIGN exp
           | mutable MUL_ASSIGN exp
           | mutable DIV_ASSIGN exp
           | mutable INCREMENTO
           | mutable DECREMENTO
           | simpleExp'''

def p_simpleExp(p):
    '''simpleExp : simpleExp OR andExp
                 | andExp'''

def p_andExp(p):
    '''andExp : andExp AND unaryRelExp
              | unaryRelExp'''

def p_unaryRelExp(p):
    '''unaryRelExp : NOT unaryRelExp
                   | relExp'''

def p_relExp(p):
    '''relExp : minmaxExp relop minmaxExp 
              | minmaxExp'''

def p_relop(p):
    '''relop : MENORIGU
             | MENOR
             | MAYOR
             | MAYORIGU
             | IGUALIGUAL
             | DIF'''

def p_minmaxExp(p):
    '''minmaxExp : minmaxExp minmaxop sumExp 
                 | sumExp'''

def p_minmaxop(p):
    '''minmaxop : OUTPUT  
                | INPUT '''

def p_sumExp(p):
    '''sumExp : sumExp sumop mulExp
              | mulExp'''

def p_sumop(p):
    '''sumop : SUMA
             | RESTA'''
   
def p_mulExp(p):
    ''' mulExp : mulExp mulop unaryExp
               | unaryExp  '''

def p_mulop(p):
    '''mulop : MULT
             | DIAGINV 
             | PORCENT'''
             
def p_unaryExp(p):
    ''' unaryExp : unaryop unaryExp 
                 | factor'''

def p_unaryop(p):
    '''unaryop : RESTA 
               | MULT 
               | INTERR'''
def p_factor(p):
    '''factor : inmutable 
              | mutable '''
    
def p_mutable(p):
    '''mutable : ID 
               | ID CORIZQ exp CORDER '''

def p_inmutable(p):
    ''' inmutable : PARIZQ exp PARDER 
                  | call 
                  | constant '''

def p_call(p):
    ''' call : ID PARIZQ args PARDER'''

def p_args(p):
    ''' args : argList 
             | empty'''

def p_argList(p):
    '''argList : argList COMA exp 
               | exp'''
      
def p_constant(p):
    '''constant : ENTERO 
                | DECIMAL 
                | CHAR
                | STRING
                | TRUE
                | FALSE'''


def p_error(p):
    if p:
        print(f"Error de sintaxis en '{p.value}' en la línea {p.lineno}")
    else:
        print("Error de sintaxis en EOF")

# Construir el analizador sintáctico
parser = yacc.yacc()

# Función para leer y analizar un archivo
def parse_file(file_path):
    with open(file_path, 'r', encoding="utf8") as file:
        input_data = file.read()
        parser.parse(input_data)


file_path = 'test.c'

parse_file(file_path)
