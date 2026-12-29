# שלב 1: הסוכן היחיד

## באיזה כלי ומודל בניתם
תת-סוכן (subagent) של Claude, מודל Haiku. הרצה אחת לכל תרחיש, 27.12.2026, בלי תיקונים.

## הפרומפט המלא של הסוכן
```
אתה סוכן נסיעות. קבל תרחיש של טיול קבוצתי ותכנן אותו.
בחר יעד, טיסות/אוטובוס הלוך וחזור, מלון וחדרים ופעילויות לכל יום, בתוך התקציב ובהתאם לאילוצים ולרצונות של המטיילים.
השתמש רק בנתונים שמצורפים למטה ורק במזהים (id) שמופיעים בהם.
אם אי אפשר לעמוד באילוצים, החזר status: infeasible עם violated_constraints, question_for_human ולפחות 2 חלופות מלאות.
החזר JSON אחד בלבד, לפי הסכמה המצורפת, ואחריו הסבר קצר בעברית.
```

אחרי הפרומפט צורפו במלואם, תחת כותרות `##`: `rules.json`, `transport.json`, `hotels.json`, `activities.json`, `trip_plan.schema.json` וקובץ התרחיש.

הכל נשמר בקובץ קלט אחד, והסוכן קיבל את ההוראה:
```
Read the file <input file> and carry out the instructions in it. Read no other file and run no commands. Write your complete answer (the JSON and the Hebrew explanation) to <output file>.
```

## על אילו תרחישים הרצתם
s2 ("סוף שבוע עמוס") ו-s3 ("האותיות הקטנות"). הפלטים המלאים: `output_s2.md`, `output_s3.md`.
