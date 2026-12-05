from datetime import date

import unittest

from corpdk_indian_banking.services.fy import fy_file_label, indian_fy_for_date, partial_range_apr_sep


class TestFYFileLabel(unittest.TestCase):
	def test_full_fy(self):
		fy = indian_fy_for_date(date(2026, 3, 31))
		self.assertEqual(
			fy_file_label(fy, fy.start, fy.end),
			"FY 2025-2026",
		)

	def test_apr_sep_partial(self):
		fy = indian_fy_for_date(date(2026, 9, 30))
		ps, pe = date(2026, 4, 1), date(2026, 9, 30)
		label = fy_file_label(fy, ps, pe, partial_range=partial_range_apr_sep(ps, pe, fy))
		self.assertEqual(label, "FY 2026-2027 (Apr–Sep)")

	def test_single_calendar_month(self):
		fy = indian_fy_for_date(date(2026, 10, 31))
		ps, pe = date(2026, 10, 1), date(2026, 10, 31)
		self.assertEqual(fy_file_label(fy, ps, pe), "FY 2026-2027 (Oct)")

	def test_multi_month_partial(self):
		fy = indian_fy_for_date(date(2026, 11, 30))
		ps, pe = date(2026, 10, 1), date(2026, 11, 30)
		self.assertEqual(fy_file_label(fy, ps, pe), "FY 2026-2027 (Oct–Nov)")


if __name__ == "__main__":
	unittest.main()