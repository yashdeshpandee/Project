# ==============================================
#  RESUME AND JOB MATCH ANALYZER
#  Before running:  pip install rich
#  Run:             python resume_job_analyzer.py
# ==============================================

# ---------- 1. MODULES ----------
from datetime import datetime      # built-in module
from rich import print             # external module (installed with pip)

# ---------- 2. TUPLE (fixed values that never change) ----------
LEVELS = ("Beginner", "Good", "Excellent")

# ---------- 3. INPUT (input() always returns a string) ----------
print("[bold cyan]===== RESUME AND JOB MATCH ANALYZER =====[/bold cyan]")

name = input("Your name: ").strip().title()
email = input("Your email: ").strip().lower()
experience = input("Your experience in years (example 2): ").strip()
required = input("Experience the job needs in years (example 1): ").strip()
resume_text = input("Your skills (comma separated): ")
job_text = input("Job skills (comma separated): ")

# ---------- 4. STRING FUNCTIONS (clean the text) ----------
# split() + join() turns many spaces into one space
resume_text = " ".join(resume_text.lower().split())
job_text = " ".join(job_text.lower().split())

# remove the spaces around commas
resume_text = resume_text.replace(" ,", ",").replace(", ", ",")
job_text = job_text.replace(" ,", ",").replace(", ", ",")

# ---------- 5. LIST -> SET (a set removes duplicates) ----------
resume_list = resume_text.split(",")
job_list = job_text.split(",")

my_skills = set(resume_list)
job_skills = set(job_list)

# remove the empty value left by an extra comma
my_skills.discard("")
job_skills.discard("")

# ---------- 6. CONDITIONS (check the input first) ----------
at = email.find("@")               # position of @, or -1 if missing

if name == "":
    print("[red]Error: name cannot be empty.[/red]")
elif at < 1 or "." not in email[at:]:
    print("[red]Error: please enter a valid email.[/red]")
elif not (experience.isdecimal() and required.isdecimal()):
    print("[red]Error: experience must be a whole number, like 2.[/red]")
elif len(my_skills) == 0 or len(job_skills) == 0:
    print("[red]Error: please enter at least one skill in both lists.[/red]")
else:
    # ---------- 7. EXPLICIT TYPECASTING (str -> int) ----------
    experience = int(experience)
    required = int(required)

    # ---------- 8. SET OPERATORS ----------
    matched = my_skills & job_skills      # in both
    missing = job_skills - my_skills      # job needs, you don't have
    extra = my_skills - job_skills        # you have, job doesn't ask

    # ---------- 9. ARITHMETIC OPERATORS ----------
    # int / int gives a float, round() gives an int
    score = round(len(matched) / len(job_skills) * 100)

    # ---------- 10. IF / ELIF / ELSE ----------
    if score >= 80:
        level = LEVELS[2]
        color = "green"
    elif score >= 50:
        level = LEVELS[1]
        color = "yellow"
    else:
        level = LEVELS[0]
        color = "red"

    # ---------- 11. CONDITIONAL EXPRESSIONS ----------
    exp_result = "Yes" if experience >= required else "No"
    matched_text = ", ".join(sorted(matched)) if matched else "None"
    missing_text = ", ".join(sorted(missing)) if missing else "None"
    extra_text = ", ".join(sorted(extra)) if extra else "None"

    if score >= 70 and experience >= required:
        advice = "Strong match. Apply now!"
    elif score >= 70:
        advice = "Skills match, but your experience is less than required."
    else:
        advice = "Learn the missing skills first."

    # ---------- 12. STRING SLICING (hide part of the email) ----------
    show = 3 if at > 3 else 1
    hidden_email = email[:show] + "***" + email[at:]

    # score bar: string * int repeats the string
    filled = score // 10
    bar = "█" * filled + "░" * (10 - filled)

    # ---------- 13. DICTIONARY (store the full report) ----------
    report = {
        "name": name,
        "email": hidden_email,
        "date": datetime.now().strftime("%d-%m-%Y"),
        "score": score,
        "level": level,
        "advice": advice,
    }

    # ---------- 14. OUTPUT ----------
    print("\n[bold cyan]============ MATCH REPORT ============[/bold cyan]")
    print("Name           :", report["name"])
    print("Email          :", report["email"])
    print("Date           :", report["date"])
    print("Experience OK  :", exp_result)
    print("Matched skills :", matched_text)
    print("Missing skills :", missing_text)
    print("Extra skills   :", extra_text)
    print(f"Score          : [{color}]{bar} {report['score']}%[/{color}]")
    print(f"Level          : [{color}]{report['level']}[/{color}]")
    print("Advice         :", report["advice"])
    print("[bold cyan]======================================[/bold cyan]")
