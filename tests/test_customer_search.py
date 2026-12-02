import unittest

from src.customer_search import search_names


class CustomerSearchTests(unittest.TestCase):
    def test_matches_substrings_case_insensitively_in_input_order(self):
        self.assertEqual(
            search_names(["Ramona", "Luis", "Monica"], "MON"),
            ["Ramona", "Monica"],
        )

    def test_rejects_substrings_that_split_a_case_fold_expansion(self):
        for name, query in (("ß", "s"), ("Aß", "as"), ("ßA", "sa"), ("İ", "i")):
            with self.subTest(name=name, query=query):
                self.assertEqual(search_names([name], query), [])

    def test_matches_full_case_folds_in_input_order(self):
        self.assertEqual(
            search_names(["MASS", "Maß", "Sam", "ß", "Gross"], "ss"),
            ["MASS", "Maß", "ß", "Gross"],
        )
        self.assertEqual(search_names(["OFFICE", "ofﬁce"], "ﬁ"), ["OFFICE", "ofﬁce"])
        self.assertEqual(search_names(["İ", "i"], "i\u0307"), ["İ"])

    def test_finds_a_complete_occurrence_after_a_partial_occurrence(self):
        self.assertEqual(search_names(["ß", "ßS", "S"], "s"), ["ßS", "S"])
        self.assertEqual(search_names(["sß"], "ss"), ["sß"])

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
