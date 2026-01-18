from typing import Any, List
from ..schemas._expressions import Expr
from .._query import _field, _field_builder
from ._parser import Parser

class PrefixNotationParser(Parser):
    def parse(self, expr: str) -> Expr:
        if isinstance(expr, dict):
            return self._parse_dict(expr)

        if isinstance(expr, list):
            return self._parse_list(expr)

        raise TypeError(f"unexpected object type {type(expr).__name__}")

    def _parse_field(self, field: Any) -> _field:
        return _field_builder(field)
    
    def _parse_dict(self, expr: dict) -> Expr:
        if hasattr(expr, "field"):
            field = expr.get("field")
            nfield = self._parse_field(field)
            return nfield.in_(expr.get("values"))

        if len(expr) == 1:
            # TODO: не помню как там с next получить первый элемент
            field = next(list(expr))
            nfield = self._parse_field(field)
            return nfield.in_(expr.get(field))

        raise TypeError(
            f"parse() expected a dict with pattern FIELD: VALUES or 'filter': FIELD, 'values': VALUES, got {expr}"
        )

    def _parse_list(self, expr: List) -> Expr:
        if expr[0] in _field._COMPARISONS.keys():


            op, field, *rest = expr
            value = rest[0] if rest else None
            nfield = self._parse_field(field)

            result_expr = nfield.op(op, value)
            return result_expr

        # FIXME: Убрать рекурсию, сделать проход по стеку
        if expr[0] in _field._LOGICAL.keys():
            op, exprs = expr[0], [self.parse(e) for e in expr[1:]]
            logical_method = _field._LOGICAL.get(op)
            return logical_method(*exprs)

        field, values = expr
        nfield = self._parse_field(field)
        return nfield.in_(values)

