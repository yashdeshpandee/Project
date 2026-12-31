# Resume and Job Match Analyzer

A Python command-line tool that compares your skills with the skills a job needs. It shows a match score, the missing skills and simple advice.

## Features

- Match score in percent, with a score bar
- Matched, missing and extra skills
- Experience check
- Level: Beginner, Good or Excellent
- Part of the email is hidden in the report
- Clear error messages for wrong input

## How to run

```
pip install -r requirements.txt
python resume_job_analyzer.py
```

## Sample output

For the skills `Python, SQL, Git, HTML` and the job skills `Python, SQL, Git, Excel, Django`:

```
============ MATCH REPORT ============
Name           : Rahul Sharma
Email          : rah***@gmail.com
Date           : 31-12-2026
Experience OK  : Yes
Matched skills : git, python, sql
Missing skills : django, excel
Extra skills   : html
Score          : ██████░░░░ 60%
Level          : Good
Advice         : Learn the missing skills first.
======================================
```

## How the score works

Score = matched skills ÷ job skills × 100

## Python topics used

Modules, pip, variables, data types, operators, typecasting, input and output, strings, slicing, lists, tuples, sets, dictionaries and conditional expressions.

## Limitation

The tool matches exact words only, so "JS" and "JavaScript" count as different skills.
