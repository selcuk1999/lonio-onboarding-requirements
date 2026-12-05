#!/usr/bin/env python3
"""
Test the tests. Copies requirements/<process> to requirements/_mutant, injects one realistic
mistake at a time, and checks that the deterministic gates (lint + run_checks) FAIL.
A mutation that survives (gates stay green) is a blind spot of the checks.

  python3 pipeline/checks/mutation_test.py [process]
"""
import re, shutil, subprocess, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
PROCESS = sys.argv[1] if len(sys.argv) > 1 else "onboarding"
SRC = ROOT / "requirements" / PROCESS
MUT = ROOT / "requirements" / "_mutant"


def sub_in(rel, pattern, repl, count=1):
    def apply():
        p = MUT / rel
        s = p.read_text()
        s2, n = re.subn(pattern, repl, s, count=count, flags=re.M)
        if n == 0:
            raise RuntimeError(f"mutation pattern not found in {rel}: {pattern}")
        p.write_text(s2)
    return apply


def delete(rel):
    return lambda: (MUT / rel).unlink()


MUTATIONS = [
    ("never ask the spouse's date of birth (fund field left empty for married people)",
     sub_in("fields/spouse_date_of_birth.md", r"^ask_when: .*$", "ask_when: 'false'")),
    ("drop the C-permit exception from the liability rule (Maria would be asked tax questions)",
     sub_in("derived/source_tax_liable.md", r"and has_c_permit == False ", "")),
    ("insurance start = first working day (Julia's bug)",
     sub_in("derived/insurance_start_date.md", r"^compute: .*$", "compute: first_working_day")),
    ("typo in a German calculator label",
     sub_in("outputs/zh_source_tax.md", r"Minderjährig", "Minderjaehrig")),
    ("forget to map a calculator question",
     sub_in("outputs/zh_source_tax.md", r"^- target: S1:religiousAffiliation\b", "- target: HR:unused_religion")),
    ("delete a per-child question file",
     delete("fields/child_custody_type.md")),
    ("church question asked to everyone (over-collection of religion)",
     sub_in("fields/church_member.md", r"^ask_when: .*$", "ask_when: 'true'")),
    ("add a question nobody uses (photo)",
     lambda: (MUT / "fields/photo.md").write_text((MUT / "fields/first_name.md").read_text()
                                                  .replace("id: first_name", "id: photo")
                                                  .replace("first_name", "photo", 0))),
    ("cite a transcript turn that does not exist",
     sub_in("fields/first_working_day.md", r"S3:T-24", "S3:T-99")),
    ("depends_on out of sync with ask_when",
     sub_in("fields/canton.md", r"^depends_on: .*$", "depends_on: []")),
]


def gates():
    lint = subprocess.run([sys.executable, "pipeline/checks/lint.py", "_mutant"], cwd=ROOT, capture_output=True, text=True)
    if lint.returncode:
        return "lint", [l for l in lint.stdout.splitlines() if l.startswith("ERROR")][:2]
    chk = subprocess.run([sys.executable, "pipeline/checks/run_checks.py", "_mutant", "--fuzz", "300"],
                         cwd=ROOT, capture_output=True, text=True)
    if chk.returncode:
        return "run_checks", [l.strip() for l in chk.stdout.splitlines() if "FAIL" in l or l.strip().startswith("- ")][:2]
    return None, []


killed = 0
try:
    for name, mutate in MUTATIONS:
        shutil.rmtree(MUT, ignore_errors=True)
        shutil.copytree(SRC, MUT)
        mutate()
        by, why = gates()
        killed += by is not None
        print(f"{'CAUGHT ' if by else 'MISSED!'} {name}" + (f"  [{by}: {why[0][:110] if why else ''}]" if by else ""))
finally:
    shutil.rmtree(MUT, ignore_errors=True)
print(f"mutation test: {killed}/{len(MUTATIONS)} mistakes caught")
sys.exit(0 if killed == len(MUTATIONS) else 1)
