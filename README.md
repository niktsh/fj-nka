regular      ::= alternative ;

alternative  ::= sequence ( "|" alternative )? ;

sequence     ::= { element } ;

element      ::= 
                  "{" regular "}" 
                | "[" regular "]" 
                | "(" regular ")" 
                | SYMBOL ;

SYMBOL       ::= "a".."z" | "A".."Z" | "0".."9";
