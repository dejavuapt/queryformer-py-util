


- queryformer 
     -  _query V
     -   schemas -> Expr, And, Or V
            -       _expressions
            -       _field
   - parsers
     -  _parser
      - prefix_notation_parser
   - visitors
      - _visitor
      -  dto_class_visitor
      -  dict_visitor
      -  sqlalchemy_visitor
      -  ...
       


- from queryformer.schemas import Expr, And, Or, ...
- from queryformer import and_, or_, field
- from queryformer.parsers import PrefixNotationParser

d

- field('name').in_([1,2,3]) -> In(_fieldRef(...), value)
- PrefixNotationParser.parse("['in', 'id', [1,2]]") -> In(_fieldRef(...), value)
- In(...) -- DictConverter --> {"field": "name", "op": "in", "value": value}
- In(...) -- SqlConverter --> "WHERE name IN values"