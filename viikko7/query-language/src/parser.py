import re

from query_builder import QueryBuilder


_TOKEN_PATTERN = re.compile(r">=|=|<|[A-Za-z_][A-Za-z0-9_]*|-?\d+")


def _tokenize(query):
    tokens = []
    position = 0

    while position < len(query):
        if query[position].isspace():
            position += 1
            continue

        match = _TOKEN_PATTERN.match(query, position)
        if match is None:
            raise ValueError(f"Unexpected character at position {position}")

        tokens.append(match.group())
        position = match.end()

    if not tokens:
        raise ValueError("Query must not be empty")

    return tokens


class _Parser:
    def __init__(self, tokens):
        self._tokens = tokens
        self._position = 0

    def parse(self):
        builder = self._parse_or()

        if self._position != len(self._tokens):
            raise ValueError(f"Unexpected token: {self._peek()}")

        return builder.build()

    def _parse_or(self):
        branches = [self._parse_and()]

        while self._peek() == "or":
            self._take()
            branches.append(self._parse_and())

        if len(branches) == 1:
            return branches[0]
        return QueryBuilder().one_of(*branches)

    def _parse_and(self):
        builder = QueryBuilder()
        builder = builder.and_(self._parse_unary())

        while self._peek() == "and":
            self._take()
            builder = builder.and_(self._parse_unary())

        return builder

    def _parse_unary(self):
        negated = self._peek() == "not"
        if negated:
            self._take()

        builder = self._parse_predicate()
        return builder.negate() if negated else builder

    def _parse_predicate(self):
        attribute = self._take_identifier()
        builder = QueryBuilder()

        if attribute == "team":
            self._expect("=")
            team = self._take_identifier()
            return builder.plays_in(team)

        operator = self._take()
        value = self._take_integer()

        if operator == ">=":
            return builder.has_at_least(value, attribute)
        if operator == "<":
            return builder.has_fewer_than(value, attribute)

        raise ValueError(f"Unsupported operator: {operator}")

    def _take_identifier(self):
        token = self._take()
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", token):
            raise ValueError(f"Expected an identifier, got: {token}")
        return token

    def _take_integer(self):
        token = self._take()
        if not re.fullmatch(r"-?\d+", token):
            raise ValueError(f"Expected an integer, got: {token}")
        return int(token)

    def _expect(self, expected):
        token = self._take()
        if token != expected:
            raise ValueError(f"Expected {expected}, got: {token}")

    def _take(self):
        if self._position >= len(self._tokens):
            raise ValueError("Unexpected end of query")

        token = self._tokens[self._position]
        self._position += 1
        return token

    def _peek(self):
        if self._position >= len(self._tokens):
            return None
        return self._tokens[self._position]


def parse(query):
    if not isinstance(query, str):
        raise ValueError("Query must be a string")

    return _Parser(_tokenize(query)).parse()
