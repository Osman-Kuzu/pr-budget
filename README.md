# pr-budget

A diff that grew past the line budget. pr-budget counts added lines against main and exits 1 when the count is over the limit.

```
python pr-budget.py . 1
```

```
added: 2
limit: 1
pr-budget: over
```

It does not talk to GitHub. If main does not exist it diffs HEAD, which is the unstaged work. The limit is the argument, not a hidden default.

```
python test_pr-budget.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): A config file for the number, and ignoring generated files.
