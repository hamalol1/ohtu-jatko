from matchers import All, And, Not, Or, PlaysIn, HasAtLeast, HasFewerThan


class QueryBuilder:
    def __init__(self, matcher=None):
        self._matcher = matcher if matcher is not None else All()

    def plays_in(self, team):
        return QueryBuilder(And(self._matcher, PlaysIn(team)))

    def has_at_least(self, value, attr):
        return QueryBuilder(And(self._matcher, HasAtLeast(value, attr)))

    def has_fewer_than(self, value, attr):
        return QueryBuilder(And(self._matcher, HasFewerThan(value, attr)))

    def and_(self, builder):
        return QueryBuilder(And(self._matcher, builder.build()))

    def one_of(self, *builders):
        matchers = [builder.build() for builder in builders]
        return QueryBuilder(And(self._matcher, Or(*matchers)))

    def negate(self):
        return QueryBuilder(Not(self._matcher))

    def build(self):
        return self._matcher
