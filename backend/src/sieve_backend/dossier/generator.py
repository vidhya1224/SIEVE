"""Generate a shareable HTML dossier from a candidate fingerprint.

Used when a candidate has no real CV/portfolio. Recruiter can forward the URL to
hiring managers.

Spec ref: technical-spec.pdf Section 17.3.
"""


def generate_dossier_html(candidate: dict) -> str:
    """Return a single-page HTML dossier for this candidate."""
    # TODO: use Jinja2 template, render structured fingerprint into a clean page
    raise NotImplementedError
