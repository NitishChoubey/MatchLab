def assess(job, prefs):
    conflicts, unknowns = [], []
    if prefs.mode == "remote" and not job.remote:
        conflicts.append("Requires attendance")
    if prefs.mode == "onsite" and job.remote:
        conflicts.append("Remote role")
    if not job.remote and prefs.cities and job.city.casefold() not in {
        city.casefold() for city in prefs.cities
    }:
        conflicts.append("Outside selected cities")
    if any(word.casefold() in job.title.casefold() for word in prefs.exclude):
        conflicts.append("Excluded title")
    if job.pay is None:
        unknowns.append("Monthly pay undisclosed")
    elif job.pay < prefs.minimum:
        conflicts.append("Below minimum pay")
    return conflicts, unknowns
