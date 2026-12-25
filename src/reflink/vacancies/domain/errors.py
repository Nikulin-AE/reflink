from reflink.shared.errors import DomainError


class InvalidVacancy(DomainError):
    """Vacancy fields are empty or outside the catalog."""
