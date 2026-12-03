ASSIGNMENTS = {"email": 1, "sms": 3, "push": 2}


def scripted_worker(channel, feedback):
    seconds = ASSIGNMENTS[channel]
    if channel == "push" and feedback is None:
        return {"retry_after_ms": seconds}          # A
    return {"retry_after_ms": seconds * 1000}


def dispatch(ask_worker, channel, feedback=None):
    result = ask_worker(channel, feedback)
    delay = result.get("retry_after_ms")
    if type(delay) is not int or delay < 0:         # B
        raise ValueError(f"{channel}: bad handoff")
    return result


def integration_check(results):
    failures = {}
    for channel, result in results.items():
        expected = ASSIGNMENTS[channel] * 1000      # C
        if result["retry_after_ms"] != expected:
            failures[channel] = f"expected {expected}"
    return failures


def orchestrate(ask_worker, max_redispatch=1):
    results = {name: dispatch(ask_worker, name)
               for name in ASSIGNMENTS}
    print("local checks passed:", list(results))
    failures = integration_check(results)
    for _ in range(max_redispatch):
        if not failures:
            break
        print("rejected:", failures)
        for name, reason in failures.items():       # D
            results[name] = dispatch(
                ask_worker, name, reason)
        failures = integration_check(results)
    if failures:
        raise RuntimeError(f"unresolved: {failures}")  # E
    print("integration passed:", list(results))
    return results


if __name__ == "__main__":
    orchestrate(scripted_worker)
