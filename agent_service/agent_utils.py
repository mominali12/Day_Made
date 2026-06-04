from datetime import datetime

def normalize_calendar_times(args: dict) -> dict:
    start = args.get("startTime")
    end = args.get("endTime")

    if not start or not end:
        return args

    # If date-only → keep consistent
    if len(start) == 10 and len(end) == 10:
        return args

    # If datetime → force both to include timezone if missing
    if "T" in start and "T" in end:

        if "+" not in start:
            start = start + "+02:00"
        if "+" not in end:
            end = end + "+02:00"

        args["startTime"] = start
        args["endTime"] = end

    return args