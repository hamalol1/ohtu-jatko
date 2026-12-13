# Query language

The query language turns a text expression into a matcher for player records.
The public entry point is `parse` in `src/parser.py`. It returns a built matcher,
which can be passed to `Statistics.matches` or tested directly against a player.

## Syntax

```text
query        := disjunction
disjunction  := conjunction ("or" conjunction)*
conjunction  := unary ("and" unary)*
unary        := ["not"] predicate
predicate    := "team" "=" identifier
              | identifier ">=" integer
              | identifier "<" integer
identifier   := [A-Za-z_][A-Za-z0-9_]*
integer      := -?[0-9]+
```

Logical operators are lowercase. Whitespace between tokens is ignored.
`not` applies to the next predicate only; parentheses are not supported.
Precedence, from strongest to weakest, is:

1. `not`
2. `and`
3. `or`

Examples:

```python
parse("team = NYR")
parse("goals >= 10")
parse("goals < 20")
parse("team = NYR and goals >= 10 and goals < 20")
parse("not team = NYR and goals >= 10")
```

The following expression matches players who either play for Philadelphia and
meet both Philadelphia-specific statistics, or play for Edmonton and have at
least 50 points:

```python
matcher = parse(
    "team = PHI and assists >= 10 and goals < 10 "
    "or team = EDM and points >= 50"
)
```

Here, `and` groups each team's requirements before the lower-precedence `or`.
The parser recognizes the syntax and constructs the matcher, but it does not
check whether a numeric attribute exists on the player. The attribute must be
available when the matcher is tested (for example `goals`, `assists`, or
`points`); the existing matcher uses `getattr` for that lookup. Invalid syntax
or a non-string input raises `ValueError`.

## Parsing and matcher construction

The parser first tokenizes the input, then uses recursive-descent methods that
mirror the grammar. Each predicate is built with `QueryBuilder`; logical
composition also uses its methods. The parser does not implement player
matching itself.

```mermaid
flowchart TD
    A["parse(query)"] --> B{"query is a string?"}
    B -- no --> E["Raise ValueError"]
    B -- yes --> C["Tokenize"]
    C --> D["Parse disjunction"]
    D --> F["Parse conjunction"]
    F --> G["Parse optional not"]
    G --> H["Parse predicate"]
    H --> I{"Predicate form"}
    I -- "team = identifier" --> J["QueryBuilder.plays_in"]
    I -- "attribute >= integer" --> K["QueryBuilder.has_at_least"]
    I -- "attribute < integer" --> L["QueryBuilder.has_fewer_than"]
    J --> M["Compose branches with and_ / one_of"]
    K --> M
    L --> M
    G -. "if not was present" .-> N["QueryBuilder.negate"]
    N --> M
    M --> O["QueryBuilder.build()"]
    O --> P["Matcher returned by parse"]
    D --> Q{"Unexpected token or malformed input?"}
    Q -- yes --> E
```

`QueryBuilder` starts with an `All` matcher. Its predicate methods add the
existing `PlaysIn`, `HasAtLeast`, and `HasFewerThan` matchers; `and_` combines
builders with `And`, `one_of` combines alternatives with `Or`, and `negate`
wraps a builder's matcher in the existing `Not`. Finally, `build` returns the
matcher tree. Those matcher classes evaluate the predicates against players.

For the mixed `and`/`or` example, the resulting logical structure is:

```mermaid
flowchart TD
    OR["OR"]
    OR --> PHI["AND"]
    OR --> EDM["AND"]
    PHI --> P1["team = PHI"]
    PHI --> P2["assists >= 10"]
    PHI --> P3["goals < 10"]
    EDM --> E1["team = EDM"]
    EDM --> E2["points >= 50"]
```

For example, `not team = NYR and goals >= 10` is parsed as
`(not (team = NYR)) and (goals >= 10)`.

## Running and testing

From the project directory, run the example program:

```powershell
uv run python src/index.py
```

It reads the player data configured by the program and prints the matching
players. This requires network access when the configured URL is used. To run
the parser's unit tests instead:

```powershell
uv run pytest -q
```
