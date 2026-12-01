def default_detectors(*, pedantic=False, show_hint=False, minimum_password_length=8):
    from sentinel.detectors.configuration import ConfigurationDetector
    from sentinel.detectors.placeholders import PlaceholderDetector
    from sentinel.detectors.secrets import SecretDetector
    from sentinel.detectors.suspicious import SuspiciousDetector

    return [
        SecretDetector(show_hint=show_hint, minimum_password_length=minimum_password_length),
        SuspiciousDetector(),
        PlaceholderDetector(pedantic=pedantic),
        ConfigurationDetector(),
    ]
