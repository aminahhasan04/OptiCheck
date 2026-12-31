# OptiCheck

A Python tool that checks spectacle prescriptions for common entry errors before they are submitted.

## Why I built it

I'm an optometrist, and incorrectly entered prescriptions are a common reason for spectacles being remade. I built OptiCheck to help catch those mistakes early.

## What it checks

- Every power has a + or - sign (except zero) and is in 0.25 steps
- The axis is between 1 and 180, and is only asked for when there is a cyl
- Unusually high powers (sphere over 20.00, cyl over 6.00)
- A difference of more than 2.00 between the right and left eyes
- Antimetropia (one eye plus, the other minus)
- One eye in plus cyl and the other in minus cyl

If something is wrong, you can correct one eye without re-entering both.

## How to run it

You need Python 3. Download `opticheck.py`, then run:

```
python3 opticheck.py
```

## Limitations

- It can't catch a wrong value that is still believable, such as -2.50 instead of -2.00
- Prescriptions are not saved
- This is a learning project, not a clinical tool

## What I'd add next

- Building these checks into ordering software, so staff don't enter a prescription twice
- Automated tests
- Saving prescriptions to a file
