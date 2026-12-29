# תרשים זרימה

```mermaid
flowchart TD
    S[תרחיש] --> TA[סוכן הנסיעות]
    TA <--> E[eligibility]
    TA --> Q{יש יעד שלא נפסל?}
    Q -->|כן| L[logistics]
    L -->|דרך TA| AC[activities]
    AC -->|דרך TA| AS[assemble: תקציב בקוד]
    AS -->|דרך TA| AU[auditor]
    AU -->|veto, עד 3 סבבים| L
    AU -->|veto, עד 3 סבבים| AC
    AU -->|approve| F[trip_plan feasible]
    AU -->|veto בסבב 3| X[escalate]
    Q -->|לא| ALT[2 חלופות, אותו תהליך] --> H[infeasible + שאלה לנועה]
```
