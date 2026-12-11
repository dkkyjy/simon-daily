# sqlite-utils 4.3

**Date:** 2026-12-10 23:17 UTC
**Link:** https://simonwillison.net/2026/Dec/10/sqlite-utils/
**Tags:** sqlite-utils, schema-migrations, sqlite

---

> *Feed summary: Release: sqlite-utils 4.3
        As is increasingly the case this month, recording an advent calendar video about migrations in sqlite-utils inspired me to add a new feature: you can now create and u*

10th December 2026

[Release](/elsewhere/release/)
[sqlite-utils 4.3](https://github.com/simonw/sqlite-utils/releases/tag/4.3)
— Python CLI utility and library for manipulating SQLite databases

As is increasingly the case this month, recording [an advent calendar video](https://simonwillison.net/2026/Dec/10/sqlite-utils-migrations/) about migrations in `sqlite-utils` inspired me to add a new feature: you can now create and update migration files [using the CLI](https://sqlite-utils.datasette.io/en/latest/migrations.html#creating-migrations-from-the-cli). Here's an example:

```
sqlite-utils create-table creatures.db \
  creatures id integer name text --pk id -R
sqlite-utils add-column creatures.db \
  creatures weight float --record
```

`-R` is short for `--record` - in both cases it means that instead of applying the specified change to the database that change should instead be written to a `migrations.py` file.

Having constructed that file, you can apply those migrations to a database like this:

```
sqlite-utils migrate creatures.db
```

Posted [10th December 2026](/2026/Dec/10/) at 11:17 pm
