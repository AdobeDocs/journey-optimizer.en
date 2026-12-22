import importlib.util
import unittest
from pathlib import Path


spec = importlib.util.spec_from_file_location(
    "check_list_intros", Path(__file__).with_name("check-list-intros.py")
)
assert spec is not None and spec.loader is not None
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class ListIntroductionTests(unittest.TestCase):
    def test_missing_intro_reports_first_item_only(self):
        self.assertEqual(checker.find_gaps("## Create a journey\n\n1. Open Journeys.\n\n1. Create.\n"), [3])

    def test_existing_prose_is_preserved(self):
        self.assertEqual(
            checker.find_gaps("## Create a journey\n\nTo create a journey, follow these steps:\n\n1. Open Journeys.\n"),
            [],
        )

    def test_bullets_and_nested_numbered_lists_are_not_flagged(self):
        self.assertEqual(
            checker.find_gaps("## Permissions\n\n* Manage journeys\n\n    1. Nested item\n\n- View journeys\n"),
            [],
        )

    def test_comments_do_not_supply_context_or_change_line_numbers(self):
        self.assertEqual(
            checker.find_gaps("## Configure\n\n<!-- internal\n1. Hidden step\n-->\n\n1. Open settings.\n"),
            [7],
        )

    def test_fenced_examples_are_ignored(self):
        for fence in ("```", "~~~~"):
            with self.subTest(fence=fence):
                self.assertEqual(
                    checker.find_gaps(f"## Example\n\n{fence}text\n## Not a heading\n1. Example\n{fence}\n\n1. Real step\n"),
                    [8],
                )

    def test_shorter_or_different_fences_do_not_end_example(self):
        self.assertEqual(
            checker.find_gaps("## Example\n\n````text\n```\n~~~\n## Example heading\n1. Example\n````\n\n1. Real step\n"),
            [10],
        )

    def test_metadata_and_indented_ordered_markers(self):
        self.assertEqual(
            checker.find_gaps("---\ntitle: Configure\nsteps:\n  1. Metadata\n---\n\n## Configure\n\n   1) Open settings.\n"),
            [9],
        )

    def test_tab_and_expandable_sections_need_their_own_context(self):
        self.assertEqual(
            checker.find_gaps(
                "Choose a channel.\n\n>[!TAB Email]\n\n1. Open email.\n\n"
                ">[!TAB Push]\n\nTo configure push, follow these steps:\n\n1. Open push.\n\n"
                "+++ Configure credentials\n\n1. Open credentials.\n\n+++\n"
            ),
            [5, 15],
        )

    def test_callouts_and_images_do_not_replace_an_introduction(self):
        self.assertEqual(
            checker.find_gaps(
                "## Configure\n\n>[!CONTEXTUALHELP]\n>id=\"settings\"\n"
                ">abstract=\"Configure settings.\"\n\n![Settings](settings.png)\n\n1. Open settings.\n"
            ),
            [9],
        )

    def test_comment_markers_in_code_do_not_hide_real_lists(self):
        self.assertEqual(
            checker.find_gaps("## Example\n\n```html\n<!-- Example\n```\n\n1. Real step\n"),
            [7],
        )


if __name__ == "__main__":
    unittest.main()
