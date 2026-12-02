import unittest

from src.customer_search import search_names


class CustomerSearchTests(unittest.TestCase):
    def test_matches_substrings_case_insensitively_in_input_order(self):
        self.assertEqual(
            search_names(["Ramona", "Luis", "Monica"], "MON"),
            ["Ramona", "Monica"],
        )

    def test_blank_queries_return_no_matches(self):
        for query in ("", " ", "\t\n"):
            with self.subTest(query=query):
                self.assertEqual(search_names(["Ana Maria", "A\t\nB"], query), [])

    def test_trims_query_edges_and_preserves_internal_spaces(self):
        self.assertEqual(
            search_names(["Jo  Ann", "Jo Ann", "JO  ANNE"], "\tjo  an \n"),
            ["Jo  Ann", "JO  ANNE"],
        )


if __name__ == "__main__":
    unittest.main()
