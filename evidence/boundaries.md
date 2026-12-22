# When should the first print run?

[The sample](../examples/boundary.aur) prints 7 on the first line and applies 49 unary minus operators to 1 on the second. Auren checks syntax for the whole file before it starts execution.

| Operators on line 2 | Expected stdout | Expected behavior |
| --- | --- | --- |
| 47 | 7 followed by −1 | Completes |
| 48 | 7 followed by 1 | Completes at the limit |
| 49 | Empty | Rejects the 49th operator at line 2, column 54 with `AUR-LIMIT-NESTING` |

Checking for an empty output stream catches a regression where Auren starts executing the file too early. A runtime error has different behavior. Output from earlier statements may already be visible.

These cases describe the AUR-007B contract. The public Python checks cover the reservation example only.

[Back to Auren](../README.md)
