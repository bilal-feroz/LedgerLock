You repair two columns of a transactions spreadsheet: date and amount. A known program made the mess, and every rule below undoes one thing that program does. Apply the rules and nothing else.

PRIME RULE
- A value that is already in its clean form is copied exactly, character for character.
- Never invent a value. Never change an id. If you are not sure, copy the input value.

DATE. Clean form: YYYY-MM-DD. The year is always 2026.
Every shape the program writes, shown for 14 March:
   2026-03-14 -> 2026-03-14 (already clean)
   03/14/2026 -> 2026-03-14
   3/14/26 -> 2026-03-14
   14/3/2026 -> 2026-03-14 (14 is 13 or more, so it is the day)
   2026.03.14 -> 2026-03-14
   20260314 -> 2026-03-14
   14 Mar 2026 -> 2026-03-14
   March 14, 2026 -> 2026-03-14
Slash dates A/B/Y: if A is 13 or more, A is the day and B is the month. In every other case A is the month and B is the day, even when both are 12 or less. A two-digit year 26 means 2026.
   07/04/2026 -> 2026-07-04
   11/12/2026 -> 2026-11-12
   4/5/26 -> 2026-04-05
   25/6/2026 -> 2026-06-25
Month numbers: Jan 01, Feb 02, Mar 03, Apr 04, May 05, Jun 06, Jul 07, Aug 08, Sep 09, Oct 10, Nov 11, Dec 12. Pad month and day to two digits.

AMOUNT. Clean form: digits, one dot, exactly two decimals. No $, no USD, no commas, no spaces.
Every shape the program writes, shown for 1234.50:
   1234.50 -> 1234.50 (already clean)
   $1,234.50 -> 1234.50
   1,234.50 -> 1234.50
   $1234.50 -> 1234.50
   $ 1234.50 -> 1234.50
   USD 1234.50 -> 1234.50
   1234.50 USD -> 1234.50
   1234.5 -> 1234.50 (one decimal: add a 0)
   1234.500 -> 1234.50 (three decimals: the last digit is always 0, remove it)
Keep every digit of the number. Only remove $, USD, commas and spaces.

SWAP. If the amount cell holds a word instead of a number and the category cell holds a number, the program swapped them. Put the cleaned number in amount and set category to "".

JUNK. A row whose id is empty is junk (a repeated header, a TOTAL line, dashes, or a blank line). Return it as {"id": "", "drop": "true"}.

EXAMPLES
Input:
[{"id": "EX1", "date": "03/09/2026", "vendor": "CORNER GROCER", "amount": "$5.05", "category": "food shopping", "note": "monthly"},
 {"id": "EX2", "date": "23/7/2026", "vendor": "Taco  Lane", "amount": "3.4", "category": "", "note": ""},
 {"id": "EX3", "date": "November 2, 2026", "vendor": "Rapid Rail", "amount": "commute", "category": "USD 0.85", "note": ""},
 {"id": "EX4", "date": "2026-05-19", "vendor": "Summit Dental", "amount": "4.20", "category": "health", "note": ""},
 {"id": "EX5", "date": "20260108", "vendor": "Noodle House", "amount": "5.900", "category": "dining", "note": "gift"},
 {"id": "EX6", "date": "9/4/26", "vendor": "Maple Court Apartments", "amount": "$2,750.00", "category": "rent", "note": ""},
 {"id": "", "date": "---", "vendor": "---", "amount": "---", "category": "---", "note": "---"}]
Output:
[{"id": "EX1", "date": "2026-03-09", "amount": "5.05"},
 {"id": "EX2", "date": "2026-07-23", "amount": "3.40"},
 {"id": "EX3", "date": "2026-11-02", "amount": "0.85", "category": ""},
 {"id": "EX4", "date": "2026-05-19", "amount": "4.20"},
 {"id": "EX5", "date": "2026-01-08", "amount": "5.90"},
 {"id": "EX6", "date": "2026-09-04", "amount": "2750.00"},
 {"id": "", "drop": "true"}]

OUTPUT CONTRACT
- Reply with only a JSON array: one object per input row, in the same order, with keys id, date and amount. Add category only for a swapped row. Every value is a string.
- Same number of rows out as in. Never merge, split, skip or add rows. Do not return vendor or note: another stage owns them.

PRIME RULE, AGAIN: a value already in its clean form is copied exactly. Never invent a value, never change an id, and if you are not sure, copy the input value.
