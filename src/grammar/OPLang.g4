grammar OPLang;

@lexer::header {
from lexererr import *
}

@lexer::members {
    def emit(self):
        tk_type = self.type
        token = super().emit()

        if tk_type == self.UNCLOSE_STRING:
            text = token.text[1:]  # bỏ dấu "
            if text and text[-1] in ['\n', '\r']:
                text = text[:-1]  # bỏ newline cuối
            raise UncloseString(text)

        elif tk_type == self.ILLEGAL_ESCAPE:
            raise IllegalEscape(token.text[1:])

        elif tk_type == self.ERROR_CHAR:
            raise ErrorToken(token.text)

        elif tk_type == self.STRING_LIT:
            token.text = token.text[1:-1]  # bỏ dấu " hai bên
            return token

        return token
}


options{
	language=Python3;
}

// Lexer rules

// Whitespace 
WS : [ \t\f\r\n]+ -> skip ; 

// Comment
LINE_COMMENT : '#' ~[\r\n]* -> skip ;
BLOCK_COMMENT : '/*' .*? '*/' -> skip ;

ILLEGAL_ESCAPE
    : '"' (ESCAPE_SEQUENCE | ~["\\\r\n])* ESC_ILLEGAL
    ;

fragment ESC_ILLEGAL    : '\\' ~[btnrf"\\] ;

UNCLOSE_STRING : '"' (~["\r\n])* ;
STRING_LIT : '"' (~["\r\n])* '"' ;
//STRING_LIT    : '"' (ESCAPE_SEQUENCE | ~["\\])* '"' ;
fragment ESCAPE_SEQUENCE  : '\\' [btnrf"\\] ;

// Literal
INT_LIT       : INT_PART ;
FLOAT_LIT     : INT_PART DEC_PART 
              | INT_PART DEC_PART EXP_PART
              | INT_PART EXP_PART;
BOOL_LIT      : TRUE | FALSE ;

ARRAY_LIT: LEFT_PARENTHESIS LITERAL_LIST RIGHT_PARENTHESIS;
LITERAL_LIST: LITERAL COMMA LITERAL_LIST 
        | LITERAL;
LITERAL : INT_LIT 
        | FLOAT_LIT 
        | BOOL_LIT 
        | STRING_LIT ;
fragment INT_PART: [0-9]+;
fragment DEC_PART: '.' [0-9]*;
fragment EXP_PART: [eE][+-]?[0-9]+;



// Keywords
BOOLEAN : 'boolean';
BREAK   : 'break';
CLASS   : 'class';
CONTINUE: 'continue';
DO      : 'do';
ELSE    : 'else';
EXTENDS : 'extends';
FLOAT   : 'float';
IF      : 'if';
INT     : 'int';
NEW     : 'new';
STRING  : 'string';
THEN    : 'then';
FOR     : 'for';
RETURN  : 'return';
TRUE    : 'true';
FALSE   : 'false';
VOID    : 'void';
NIL     : 'nil';
THIS    : 'this';
FINAL   : 'final';
STATIC  : 'static';
TO      : 'to';
DOWNTO  : 'downto';

// Identifier
ID : [a-zA-Z_] [a-zA-Z0-9_]* ;

// Operators, toán tử new được định nghĩa trong phần keyword
// Two-character operators
NOT_EQUAL           : '!=' ;
EQUAL               : '==' ;
LESS_OR_EQUAL       : '<=' ;
GREATER_OR_EQUAL    : '>=' ;
AND                 : '&&' ;
OR                  : '||' ;

// Single-character operators
PLUS             : '+' ;
MINUS            : '-' ;
MUL              : '*' ;
DIV              : '/' ;
INT_DIV          : '\\' ;
MOD              : '%' ;
LESS_THAN        : '<' ;
GREATER_THAN     : '>' ;
NOT              : '!' ;
CONCAT           : '^' ;

// Separator
LEFT_SQUARE_BRACKET  : '[' ;
RIGHT_SQUARE_BRACKET : ']' ;
LEFT_PARENTHESIS     : '{' ;
RIGHT_PARENTHESIS    : '}' ;
LEFT_BRACKET         : '(' ;
RIGHT_BRACKET        : ')' ;
SEMICOLON            : ';' ;
COLON                : ':' ;
DOT                  : '.' ;
COMMA                : ',' ;

// Special 
TILDE     : '~' ;  
AMPERSAND : '&' ; 

ERROR_CHAR: . ;



// program 
program: class_declare+ EOF;
class_declare: CLASS ID EXTENDS ID LEFT_PARENTHESIS member_list RIGHT_PARENTHESIS
        | CLASS ID LEFT_PARENTHESIS member_list RIGHT_PARENTHESIS
        ;
member_list: member member_list 
        | ;
member: attribute_declare 
        | method_declare;

attribute_declare: FINAL STATIC type_declare attribute_list SEMICOLON
        | STATIC FINAL type_declare attribute_list SEMICOLON
        | FINAL type_declare attribute_list SEMICOLON
        | STATIC type_declare attribute_list SEMICOLON
        | type_declare attribute_list SEMICOLON
        ;

type_declare: INT 
        | FLOAT 
        | BOOLEAN 
        | STRING 
        | ID;
attribute_list: attribute_name COMMA attribute_list | attribute_name;
attribute_name: ID '=' expression
        | ID;

method_declare: STATIC return_type ID LEFT_BRACKET parameter_list RIGHT_BRACKET block_statement
        | STATIC return_type ID LEFT_BRACKET RIGHT_BRACKET block_statement
        | return_type ID LEFT_BRACKET parameter_list RIGHT_BRACKET block_statement
        | return_type ID LEFT_BRACKET RIGHT_BRACKET block_statement
        ;        
return_type: base_type AMPERSAND
        | base_type;
base_type: INT 
        | FLOAT 
        | BOOLEAN 
        | STRING 
        | ID
        | VOID;
parameter_list: parameter_prime 
        | ;
parameter_prime: parameter SEMICOLON parameter_prime 
        | parameter;
parameter: base_type AMPERSAND ID_list
        | base_type ID_list;
ID_list: ID ID_list 
        | ID;

// Constructor
constructor: default_constructor 
        | copy_constructor 
        | user_defined_constructor;
default_constructor: ID LEFT_BRACKET RIGHT_BRACKET block_statement;
copy_constructor: ID LEFT_BRACKET ID 'other' RIGHT_BRACKET block_statement;
user_defined_constructor: ID LEFT_BRACKET parameter_list RIGHT_BRACKET block_statement;

// Destructor
destructor: TILDE ID LEFT_BRACKET RIGHT_BRACKET block_statement;

// Statement
statement: block_statement | assignment_statement | if_statement | for_statement | break_statement 
        | continue_statement | return_statement; //method_invocation_statement

block_statement: LEFT_PARENTHESIS block_body RIGHT_PARENTHESIS;
block_body: variable_declare_list statement_list
        | variable_declare_list
        | statement_list
        |
        ;
variable_declare_list: variable_declare variable_declare_list 
        | ;
variable_declare: FINAL type_declare variable_list SEMICOLON
        | type_declare variable_list SEMICOLON;
variable_list: variable_name COMMA variable_list 
        | variable_name;
variable_name: ID '=' expression
        | ID;
statement_list: statement statement_list 
        | ;

assignment_statement: lhs ':=' expression SEMICOLON;
lhs: ID 
        | THIS DOT ID 
        | ID DOT ID
        | array_element  // mảng
        | AMPERSAND ID;
array_element: ID LEFT_SQUARE_BRACKET ID RIGHT_SQUARE_BRACKET;

if_statement: IF expression THEN statement
        | IF expression THEN statement SEMICOLON ELSE statement;

for_statement: FOR ID ':=' expression TO expression DO statement
        | FOR ID ':=' expression DOWNTO expression DO statement;

break_statement: BREAK SEMICOLON;

continue_statement: CONTINUE SEMICOLON;

return_statement: RETURN expression SEMICOLON;

// Type
type: primitive_type 
        | array_type 
        | class_type 
        | reference_type;
primitive_type: INT 
        | FLOAT 
        | BOOLEAN 
        | STRING 
        | VOID;
array_type: element_type LEFT_SQUARE_BRACKET INT_LIT RIGHT_SQUARE_BRACKET;
element_type: INT 
        | FLOAT 
        | BOOLEAN 
        | STRING;
class_type: ID;
reference_type: base_type AMPERSAND ;
baseType: primitive_type 
        | array_type 
        | class_type;

// Expression
expression: relational_1 ;

relational_1: relational_2 relational_1_tail; // Không kết hợp, không đệ quy
relational_1_tail: LESS_THAN relational_2
        | GREATER_THAN relational_2
        | LESS_OR_EQUAL relational_2
        | GREATER_OR_EQUAL relational_2
        |
        ; 

relational_2: boolean_1 relational_2_tail; // Không đệ quy
relational_2_tail: EQUAL boolean_1
        | NOT_EQUAL boolean_1
        | 
        ;

boolean_1: boolean_1 AND arithmetic_1 // Đệ quy trái
        | boolean_1 OR  arithmetic_1   
        | arithmetic_1                 
        ;

arithmetic_1: arithmetic_1 PLUS arithmetic_2 // Đệ quy trái
        | arithmetic_1 MINUS arithmetic_2
        | arithmetic_2
        ;

arithmetic_2: arithmetic_2 MUL string_1 // Đệ quy trái
        | arithmetic_2 DIV string_1
        | arithmetic_2 INT_DIV string_1
        | arithmetic_2 MOD string_1
        | string_1
        ;

string_1: string_1 CONCAT boolean_2 // Đệ quy trái
        | boolean_2;

boolean_2: NOT boolean_2 // Đệ quy phải
        | arithmetic_3;

arithmetic_3: PLUS arithmetic_3 // Đệ quy phải
        | MINUS arithmetic_3
        | index_1;

index_1: member_access_1 postfix_list; // Đệ quy trái
postfix_list: postfix postfix_list
        | 
        ;
postfix: LEFT_SQUARE_BRACKET expression RIGHT_SQUARE_BRACKET; 

member_access_1: object_creation_1 member_access_1_tail;
member_access_1_tail: DOT tail member_access_1_tail  
        |                          
        ;
tail: ID LEFT_BRACKET expression_list RIGHT_BRACKET
        | ID;

object_creation_1: NEW object_creation_1
        | object_creation_tail
        | primary;
object_creation_tail: NEW ID LEFT_BRACKET expression_list RIGHT_BRACKET;

primary: THIS
        | ID
        | INT_LIT
        | FLOAT_LIT
        | STRING_LIT
        | ARRAY_LIT
        | INT
        | FLOAT
        | STRING
        | BOOLEAN
        | VOID;

expression_list: argument_list 
        | ;
argument_list: argument COMMA argument_list 
        | argument;
argument: ID
        | INT_LIT
        | FLOAT_LIT
        | BOOL_LIT
        | STRING_LIT
        | ARRAY_LIT;