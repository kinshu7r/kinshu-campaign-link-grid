from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


def label(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("campaign and link labels must be nonempty strings")
    return value.strip()


def run(job, base):
    """Create unique tagged campaign URLs."""
    parts = urlsplit(job["url"])
    if parts.scheme not in {"http", "https"} or not parts.hostname or parts.username or parts.password:
        raise ValueError("expected a public-form HTTP(S) destination without credentials")
    keys = {"utm_campaign", "utm_source", "utm_medium", "utm_content"}
    common = [(key, value) for key, value in parse_qsl(parts.query, keep_blank_values=True)
              if key.lower() not in keys]
    campaign = label(job["campaign"])
    variants = job["links"]
    if not isinstance(variants, list) or not variants:
        raise ValueError("links must contain at least one variant")
    result = []
    for variant in variants:
        tags = [("utm_campaign", campaign)]
        tags += [("utm_" + key, label(variant[key])) for key in ("source", "medium", "content")]
        result.append(urlunsplit(parts._replace(query=urlencode(common + tags))))
    if len(set(result)) != len(result):
        raise ValueError("duplicate tracking variants")
    return {"links": result}
