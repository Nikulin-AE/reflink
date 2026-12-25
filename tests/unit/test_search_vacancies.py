from reflink.vacancies.views import SearchQuery, VacancyCard, search_vacancies
from tests.unit.fakes import FakeVacancyQueries


def test_search_vacancies_returns_query_results() -> None:
    card = VacancyCard(company="Mindbox", title="Python", card_type="aggregated")
    queries = FakeVacancyQueries([card])
    query = SearchQuery(company="Mindbox", title="Python", card_type="aggregated")

    result = search_vacancies(queries, query)

    assert result == [card]
    assert queries.last_query == query
