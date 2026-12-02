-- Import the data. This is DuckDB specific syntax.
CREATE TABLE ids ( id INTEGER );
COPY ids FROM '../input/day1.txt';

-- Check the imported table
SELECT COUNT(1) FROM ids; -- 1961, matches `wc -l` command

------------------------------------------------------------------------
-- Part 1. What do you get if you multiply together the three IDs
-- which appear most often?
SELECT id, COUNT(1) FROM ids GROUP BY id ORDER BY COUNT(1) DESC LIMIT 3;
/*
┌───────┬──────────┐
│  id   │ count(1) │
│ int32 │  int64   │
├───────┼──────────┤
│   571 │        7 │
│   435 │        6 │
│   740 │        6 │
└───────┴──────────┘
*/
SELECT 571 * 435 * 740; -- 183804900

------------------------------------------------------------------------
-- Part 2. What do you get if you multiply together the three IDs
-- which appear least often?
SELECT id, COUNT(1) FROM ids GROUP BY id ORDER BY COUNT(1) ASC LIMIT 3;
/*
┌───────┬──────────┐
│  id   │ count(1) │
│ int32 │  int64   │
├───────┼──────────┤
│   701 │        1 │
│   492 │        1 │
│   596 │        2 │
└───────┴──────────┘
*/
SELECT 701 * 492 * 596; -- 205555632
