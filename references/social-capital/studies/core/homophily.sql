-- SPDX-License-Identifier: Apache-2.0
-- Bind validated integer counts. The numerator x*b - a*y can be one even
-- when each product exceeds SQLite's signed 64-bit integer range. Split
-- each operand at bit 27. The three partial differences fit in 64 bits.
-- Recombine high to low, keeping cancellation exact for a small numerator.
WITH counts(a,b,x,y,base) AS (
    VALUES (:same, :other, :tied_same, :tied_other, 1 << 27)
), parts AS (
    SELECT a,b,x,y,base,
           (x/base)*(b/base) - (a/base)*(y/base) AS hi,
           (x/base)*(b%base) + (x%base)*(b/base)
             - (a/base)*(y%base) - (a%base)*(y/base) AS mid,
           (x%base)*(b%base) - (a%base)*(y%base) AS lo
    FROM counts
)
SELECT 1.0*a / NULLIF(a+b, 0) AS baseline,
       1.0*x / NULLIF(x+y, 0) AS observed,
       100.0 * ((hi*base + mid)*base + lo)
         / NULLIF(1.0 * (a+b) * (x+y), 0) AS gapPP
FROM parts;
