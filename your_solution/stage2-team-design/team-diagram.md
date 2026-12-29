# דיאגרמת הצוות

```mermaid
flowchart TD
    TA[travel_agent]
    E[eligibility] <--> TA
    L[logistics] <--> TA
    A[activities] <--> TA
    AU[auditor] <--> TA
    TA --> P[trip_plan + trace]
    TA -.שאלה אחת.-> N[נועה]
```
