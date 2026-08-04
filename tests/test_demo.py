import unittest

import demo


class DemoTests(unittest.TestCase):
    def test_parse_json_object_accepts_code_fence(self):
        value = demo.parse_json_object('```json\n{"selected":"x"}\n```')
        self.assertEqual(value, {"selected": "x"})

    def test_parse_json_object_repairs_copilot_hard_wrap(self):
        value = demo.parse_json_object('{"se\nason":1,"title":"三体"}')
        self.assertEqual(value, {"season": 1, "title": "三体"})

    def test_normalize_title(self):
        self.assertEqual(demo.normalize_title("三体 · 第一季"), "三体第一季")
        self.assertEqual(demo.normalize_title("3 Body-Problem"), "3bodyproblem")

    def test_extract_latest_play_urls_keeps_latest_per_group(self):
        play_url = (
            "第1集$https://a.test/1.m3u8#第2集$https://a.test/2.m3u8"
            "$$$线路B$https://b.test/latest.m3u8"
        )
        self.assertEqual(
            demo.extract_latest_play_urls(play_url),
            ["https://a.test/2.m3u8", "https://b.test/latest.m3u8"],
        )

    def test_exact_title_beats_related_title(self):
        intent = {
            "title": "三体",
            "keywords": ["三体"],
            "year": None,
            "type": "电视剧",
            "region": "",
            "include": [],
            "exclude": ["动画"],
        }
        exact = {
            "title": "三体",
            "subtitle": "",
            "year": "2023",
            "type": "国产剧",
            "area": "中国大陆",
            "actors": "",
            "director": "",
            "remarks": "全30集",
            "play_from": "m3u8",
            "source_index": 0,
        }
        animation = {**exact, "title": "三体动画版", "type": "国产动漫", "remarks": "动画"}
        self.assertGreater(
            demo.score_candidate(exact, intent, 10),
            demo.score_candidate(animation, intent, 10),
        )

    def test_same_work_ignores_spacing_but_respects_year(self):
        left = {"title": "三体 第一季", "year": "2024"}
        right = {"title": "三体第一季", "year": "2024"}
        wrong_year = {"title": "三体第一季", "year": "2023"}
        self.assertTrue(demo.same_work(left, right))
        self.assertFalse(demo.same_work(left, wrong_year))

    def test_source_file_is_valid(self):
        sources = demo.load_sources()
        self.assertEqual(len(sources), 10)
        self.assertEqual(sources[0]["name"], "红牛资源")


if __name__ == "__main__":
    unittest.main()
