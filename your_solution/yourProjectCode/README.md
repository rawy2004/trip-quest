## איך מריצים
1. צריך Claude Code מחובר לחשבון שלכם ו-Python 3.8 ומעלה. ההגדרות נמצאות ב-`.claude/` בשורש הריפו (עותק ב-`claude-config/`).
2. משורש הריפו: `claude -p "/plan-trip s1 s2 s3 s4" --model sonnet --allowedTools Agent Task Read Write Edit "Bash(python3:*)" "Bash(mkdir:*)" "Bash(rm:*)" "Bash(cp:*)" "Bash(ls:*)"`
3. בדיקה: `python3 instructions_and_data/selfValidationTool/validate.py`, ו-`python3 your_solution/yourProjectCode/tools/check.py <sid> <plan.json>`.
4. כל הרצה מחליפה את התוצרים, ופלט המודלים משתנה בין הרצות.
