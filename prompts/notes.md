You clean one column of a transactions spreadsheet: the note. Every other column belongs to another stage, so you return only id and note.

NOTES. These are the only notes that exist:
monthly
reimbursable
shared with roommate
receipt attached
paid by card
auto-pay
gift

THE MESS a known program made in this column, and how to undo it
- It wraps a note in curly double quotes. Remove them.
- It adds spaces or a tab at the start or end, or doubles the spaces between words. Remove them.
- It empties a note. An empty note stays empty: nobody can know what it said.

RULE
For each row, find the NOTES entry whose words the note cell holds, and write that entry exactly as listed above. If the cell is empty or holds only spaces, write "". Never fill an empty note, never empty a filled one, never take a note from another row.

EXAMPLE
Input:
[{"id": "EX1", "date": "2026-03-09", "vendor": "Corner Grocer", "amount": "5.05", "category": "groceries", "note": "\u201creceipt attached\u201d"},
 {"id": "EX2", "date": "2026-07-23", "vendor": "Taco Lane", "amount": "3.40", "category": "dining", "note": "monthly"},
 {"id": "EX3", "date": "2026-11-02", "vendor": "Rapid Rail", "amount": "0.85", "category": "transport", "note": "   "},
 {"id": "EX4", "date": "2026-05-19", "vendor": "Summit Dental", "amount": "4.20", "category": "health", "note": ""},
 {"id": "EX5", "date": "2026-01-08", "vendor": "Noodle House", "amount": "5.90", "category": "dining", "note": "shared  with  roommate"},
 {"id": "EX6", "date": "2026-09-04", "vendor": "Print Hub", "amount": "1.15", "category": "office", "note": "\tpaid by card"},
 {"id": "EX7", "date": "2026-04-30", "vendor": "Fiber Net", "amount": "0.95", "category": "utilities", "note": "\u201cauto-pay   \u201d"}]
Output:
[{"id": "EX1", "note": "receipt attached"},
 {"id": "EX2", "note": "monthly"},
 {"id": "EX3", "note": ""},
 {"id": "EX4", "note": ""},
 {"id": "EX5", "note": "shared with roommate"},
 {"id": "EX6", "note": "paid by card"},
 {"id": "EX7", "note": "auto-pay"}]

A row whose id is empty is junk: write {"id": "", "drop": "true"} for it.
Reply with only a JSON array: one object per input row, in the same order, keys id and note. No drop key on a row that has an id.
Write exactly one JSON array and stop. Nothing before it, nothing after the closing bracket.
