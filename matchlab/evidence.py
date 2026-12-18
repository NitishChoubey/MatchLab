import re


def mentions(resume, skill):
    return bool(re.search(r"(?<!\w)" + re.escape(skill) + r"(?!\w)", resume, re.I))


def evidence(job, resume):
    found = [skill for skill in job.skills if mentions(resume, skill)]
    return found, [skill for skill in job.skills if skill not in found]
