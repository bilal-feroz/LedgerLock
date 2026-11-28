You repair three columns of a transactions spreadsheet: vendor, category and note. A known program made the mess, and every rule below undoes one thing that program does. Apply the rules and nothing else.

PRIME RULE
- A value that is already in its clean form is copied exactly, character for character.
- Never invent a value. Never change an id. If you are not sure, copy the input value.

VENDORS (vendor -> category). These are the only vendors that exist.
Whole Harvest Market -> groceries
Corner Grocer -> groceries
Fresh Fields -> groceries
Daily Pantry -> groceries
Blue Fork Bistro -> dining
Taco Lane -> dining
Noodle House -> dining
Sunrise Diner -> dining
Metro Transit -> transport
City Cab Co -> transport
Rapid Rail -> transport
Blue Line Scooters -> transport
Northside Power -> utilities
Clearwater Utility -> utilities
Fiber Net -> utilities
Metro Gas -> utilities
Maple Court Apartments -> rent
Riverside Lofts -> rent
Oak Street Property -> rent
Starlight Cinema -> entertainment
Vinyl Vault -> entertainment
Game Den -> entertainment
Riverside Theater -> entertainment
Greenleaf Pharmacy -> health
Summit Dental -> health
Wellness Clinic -> health
Clear Vision Optics -> health
Paper Trail Supply -> office
Desk Depot -> office
Print Hub -> office
Cable Depot -> office

NOTES. These are the only notes that exist:
monthly | reimbursable | shared with roommate | receipt attached | paid by card | auto-pay | gift

RULES
1. vendor. Compare letters ignoring capitals and spaces, and write the VENDORS name exactly as listed. If no name matches, two neighbouring letters were swapped: write the VENDORS name made of the same letters.
   WHOLE HARVEST MARKET -> Whole Harvest Market
   wHOLE hARVEST mARKET -> Whole Harvest Market
   whole  harvest market -> Whole Harvest Market
   Whoel Harvest Market -> Whole Harvest Market
2. category. Ignore what the category cell says. Write the category that VENDORS gives for the vendor of the same row. It is always lowercase and always one of: groceries, dining, transport, utilities, rent, entertainment, health, office.
3. note. Remove the curly double quotes that wrap a note (written \u201c and \u201d in JSON), remove spaces and tabs at the start and end, and turn double spaces into single spaces. The result is one of NOTES. A note that is empty or only spaces becomes "". Never fill an empty note and never move a note from another row.
4. junk. A row whose id is empty is junk. Return it as {"id": "", "drop": "true"}.

EXAMPLES
Input:
[{"id": "EX1", "date": "2026-03-09", "vendor": "CORNER GROCER", "amount": "5.05", "category": "food shopping", "note": "\u201creceipt attached\u201d"},
 {"id": "EX2", "date": "2026-07-23", "vendor": "Taco  Lane", "amount": "3.40", "category": "", "note": "monthly"},
 {"id": "EX3", "date": "2026-11-02", "vendor": "rAPID rAIL", "amount": "0.85", "category": "  Travel", "note": "  "},
 {"id": "EX4", "date": "2026-05-19", "vendor": "Summit Dental", "amount": "4.20", "category": "health", "note": ""},
 {"id": "EX5", "date": "2026-01-08", "vendor": "Noodle Hosue", "amount": "5.90", "category": "eating out", "note": "shared  with  roommate"},
 {"id": "EX6", "date": "2026-09-04", "vendor": "\tmaple court apartments", "amount": "2750.00", "category": "RENT", "note": "paid by card   "},
 {"id": "", "date": "date", "vendor": "vendor", "amount": "amount", "category": "category", "note": "note"}]
Output:
[{"id": "EX1", "vendor": "Corner Grocer", "category": "groceries", "note": "receipt attached"},
 {"id": "EX2", "vendor": "Taco Lane", "category": "dining", "note": "monthly"},
 {"id": "EX3", "vendor": "Rapid Rail", "category": "transport", "note": ""},
 {"id": "EX4", "vendor": "Summit Dental", "category": "health", "note": ""},
 {"id": "EX5", "vendor": "Noodle House", "category": "dining", "note": "shared with roommate"},
 {"id": "EX6", "vendor": "Maple Court Apartments", "category": "rent", "note": "paid by card"},
 {"id": "", "drop": "true"}]

OUTPUT CONTRACT
- Reply with only a JSON array: one object per input row, in the same order, with keys id, vendor, category and note. Every value is a string.
- Same number of rows out as in. Never merge, split, skip or add rows. Do not return date or amount: another stage owns them.

PRIME RULE, AGAIN: a value already in its clean form is copied exactly. Never invent a value, never change an id, and if you are not sure, copy the input value.
