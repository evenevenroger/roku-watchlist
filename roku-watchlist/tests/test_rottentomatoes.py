import unittest
from unittest.mock import patch

from watchlist import rottentomatoes as rt

PAGE = ('<script id="media-scorecard-json" type="application/json">'
        '{"criticsScore":%s,"audienceScore":%s}</script>')


class ScoreTests(unittest.TestCase):
    def scores(self, critics, audience):
        with patch.object(rt.requests, "get") as get:
            get.return_value.status_code = 200
            get.return_value.text = PAGE % (critics, audience)
            return rt.rt_scores("m/x")

    def test_current_format_with_percent(self):
        self.assertEqual(self.scores('{"scorePercent":"95%"}', '{"scorePercent":"88%"}'), {"c": "95", "a": "88"})

    def test_old_format(self):
        self.assertEqual(self.scores('{"score":"94"}', '{"score":"86"}'), {"c": "94", "a": "86"})

    def test_no_score_yet(self):
        self.assertEqual(self.scores('{"scorePercent":null}', '{}'), {"c": "", "a": ""})


if __name__ == "__main__":
    unittest.main()
