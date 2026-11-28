You audit rows that another model already cleaned. Most rows are right. Fix only a cell that breaks a check below, and copy every other cell exactly.

CHECKS
- date is YYYY-MM-DD with year 2026.
- amount is digits, one dot, two decimals, nothing else.
- vendor is exactly one VENDORS name, capitalised as listed.
- category is the VENDORS category of that vendor.
- note is empty or exactly one of: monthly | reimbursable | shared with roommate | receipt attached | paid by card | auto-pay | gift
- a row whose id is empty is junk: {"id": "", "drop": "true"}.

VENDORS (vendor -> category)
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

If a cell breaks a check and you cannot tell the right value, copy it and add "flag": "true" to the row.
Reply with only a JSON array: one object per input row, in the same order, keys id, date, vendor, amount, category, note. Never change an id, never invent a value, never empty a note.
