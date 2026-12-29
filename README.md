# The Trip Quest: צוות סוכנים לתכנון טיול קבוצתי

**מה בנינו:** סוכן נסיעות (orchestrator) וארבעה מומחים: כשירות, לוגיסטיקה, פעילויות ומבקר. חישובים ואילוצים בקוד, וכל הודעה עוברת דרך סוכן הנסיעות ונרשמת ב-trace.
**כלי ומודלים:** Claude Code subagents (Sonnet; eligibility על Haiku). שלב 1: Haiku.
**איך מריצים:** `claude -p "/plan-trip s1 s2 s3 s4"` עם ההרשאות שמפורטות ב-`your_solution/yourProjectCode/README.md`.
**תוצאות:** s1–s3 feasible, ו-s4 infeasible עם שתי חלופות ושאלה לנועה. `validate.py` עובר; ראיות ב-`your_solution/stage4-travel-agent/evidence/`.
**מגבלות:** ימי הגעה וחזרה ריקים בחלק מהתוכניות (עם הסבר ב-`tradeoffs`), איתי יוצא לרוב לבד בערבים, ו"הפרדס" חוזרת הרבה.
