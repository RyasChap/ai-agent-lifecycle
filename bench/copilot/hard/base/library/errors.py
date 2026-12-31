class Problem(Exception):
    """Something the person can be told about."""
    status = 400


class NotFound(Problem):
    status = 404


class NotAllowed(Problem):
    status = 403


class Clash(Problem):
    status = 409
