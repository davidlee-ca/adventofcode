# Advent of Code 2026 SQL solution

## DuckDB

DuckDB is an open-source, column-oriented, analytical SQL database that can run virtually anywhere. Sometimes described as "analytical SQLite," it's well suited for tackling Advent of Code challenges with SQL.

In Macs, you can use Homebrew: `brew install duckdb`. You can also run DuckDB on a variety of platforms and runtimes: see their [Installation](https://duckdb.org/docs/2.0/installation) page.

## Try it out

The input data I downloaded from the Advent of Code website are not replicated here. I put them in `input/` directory and reference them in a relative path:

```shell
cd $(git rev-parse --show-toplevel)/sql
duckdb < day1.sql  # SQL has '../input/day1.txt' hardcoded in
```
