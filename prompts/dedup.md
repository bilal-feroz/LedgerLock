You find repeated ids in a short list of transaction rows. All rows in the list share one category, so every copy of a transaction is in this list.

The program that made the mess copied some rows. A copy keeps the id of its original, so a repeated id means copies of one transaction. The referee keeps exactly one copy of each id and refuses to remove any id that appears only once, so a mistake here cannot lose a real row.

RULES
1. Write each distinct id once, in the order it first appears.
2. If that id appears on two or more rows of the list, add "drop": "true".
3. A row whose id is empty is junk: write {"id": "", "drop": "true"} for it.
4. Write no other keys. Do not copy dates, vendors, amounts, categories or notes.

EXAMPLE
Input:
[{"id": "EX7", "date": "2026-02-11", "vendor": "Game Den", "amount": "4.10", "category": "entertainment", "note": ""},
 {"id": "EX8", "date": "2026-06-03", "vendor": "Vinyl Vault", "amount": "1.75", "category": "entertainment", "note": "gift"},
 {"id": "EX7", "date": "2026-02-11", "vendor": "Game Den", "amount": "4.10", "category": "entertainment", "note": ""},
 {"id": "EX9", "date": "2026-09-27", "vendor": "Starlight Cinema", "amount": "2.30", "category": "entertainment", "note": "monthly"}]
Output:
[{"id": "EX7", "drop": "true"}, {"id": "EX8"}, {"id": "EX9"}]

Reply with only the JSON array. Write exactly one array and stop: nothing after the closing bracket.
