# captures/ holds replay tests with the same basenames as tests/ that
# drive the frozen red before-state; examples/ holds a listing that is
# meant to fail. Both run through their own wrappers instead.
collect_ignore = [
    "captures", "corrections", "historical", "examples"
]
