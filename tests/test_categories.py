import unittest
import xml.etree.ElementTree as ET
from unittest import mock

from frogpak import categories, config, repo, site
from tests.test_page_controls import entry, page

BASE = "pond:\n  title: T\n  remote: t\napps:\n  org.example.A:\n    repo: a/b\n"


def apps(labels_per_app):
    made = []
    for i, labels in enumerate(labels_per_app):
        app = entry(f"org.example.App{i}", ["x86_64"])
        app["categories"] = labels
        made.append(app)
    return made


class LabelTests(unittest.TestCase):
    def test_main_categories_get_labels_in_order(self):
        self.assertEqual(categories.labels(["Utility", "GTK", "Network", "Audio", "AudioVideo"]),
                         ["Audio & Video", "Networking", "Utilities"])

    def test_no_main_category_is_other(self):
        self.assertEqual(categories.labels(["GTK", "TextEditor"]), ["Other"])
        self.assertEqual(categories.labels([]), ["Other"])

    def test_desktop_file(self):
        text = ("[Desktop Entry]\nName=Notes\nCategories=Office;TextEditor;\n"
                "[Desktop Action new]\nCategories=Game;\n")
        self.assertEqual(categories.from_desktop(text), ["Office", "TextEditor"])
        self.assertEqual(categories.from_desktop("[Desktop Entry]\nName=Notes\n"), [])

    def test_desktop_id_must_be_a_file_name(self):
        self.assertTrue(categories.DESKTOP_ID_RE.match("org.example.Notes.desktop"))
        self.assertFalse(categories.DESKTOP_ID_RE.match("../../etc/passwd.desktop"))


class ConfigTests(unittest.TestCase):
    def test_override(self):
        cfg = config.parse(BASE + "    categories: [Office, Utility, Office]\n")
        self.assertEqual(cfg.apps[0].categories, ("Office", "Utility"))

    def test_default_is_the_apps_own(self):
        self.assertEqual(config.parse(BASE).apps[0].categories, ())

    def test_unknown_category(self):
        with self.assertRaises(config.ConfigError) as caught:
            config.parse(BASE + "    categories: [Office, Phone]\n")
        self.assertIn("not a main category: Phone", str(caught.exception))

    def test_not_a_list(self):
        for value in ("Office", "[]"):
            with self.assertRaises(config.ConfigError):
                config.parse(BASE + f"    categories: {value}\n")


class PageTests(unittest.TestCase):
    def test_wording(self):
        html = page()
        self.assertIn("<h2>Add the remote</h2>", html)
        self.assertIn("<p>Or, once the remote is added, run:</p>", html)
        self.assertNotIn("repository is added", html)

    def test_count(self):
        self.assertIn('<h2>Apps <span class="app-count">(3)</span></h2>', page(entries=apps([["Office"]] * 3)))

    def test_picker_lists_found_categories_with_counts(self):
        html = page(entries=apps([["Office", "Utilities"]] * 5 + [["Games"]] * 4))
        self.assertIn('<label class="category-picker" hidden>', html)
        self.assertIn(">All categories (9)</option>", html)
        self.assertIn(">Games (4)</option>", html)
        self.assertLess(html.index(">Games (4)"), html.index(">Office (5)"))
        self.assertNotIn(">Science", html)
        self.assertIn('data-categories="Office|Utilities"', html)
        self.assertIn('<button type="button" class="badge category" data-category="Games"', html)

    def test_no_picker_for_few_apps_or_one_category(self):
        for labels in ([["Office"]] * 3 + [["Games"]] * 3, [["Office"]] * (site.FILTER_AFTER + 2)):
            html = page(entries=apps(labels))
            self.assertNotIn('class="category-picker"', html)
            self.assertIn('<span class="badge category" title="Category">Office</span>', html)


class BundleTests(unittest.TestCase):
    FILES = {"/export/share/applications/org.example.Notes.desktop": b"[Desktop Entry]\nCategories=Office;\n",
             "/export/share/applications/notes.desktop": b"[Desktop Entry]\nCategories=Game;\n"}

    def declared(self, xml):
        with mock.patch.object(repo, "_cat", lambda _repo, _ref, path: self.FILES.get(path)):
            return repo._declared_categories("repo", "ref", "org.example.Notes", xml and ET.fromstring(xml))

    def test_without_metainfo(self):
        self.assertEqual(self.declared(None), ["Office"])

    def test_desktop_file_named_after_the_app(self):
        self.assertEqual(self.declared("<component/>"), ["Office"])

    def test_launchable_names_the_desktop_file(self):
        self.assertEqual(self.declared('<component><launchable type="desktop-id">notes.desktop</launchable>'
                                       "</component>"), ["Game"])

    def test_launchable_outside_applications_is_ignored(self):
        self.assertEqual(self.declared('<component><launchable type="desktop-id">../x.desktop</launchable>'
                                       "</component>"), ["Office"])

    def test_metainfo_overrides_the_desktop_file(self):
        self.assertEqual(self.declared("<component><categories><category>Science</category></categories>"
                                       '<launchable type="desktop-id">notes.desktop</launchable></component>'),
                         ["Science"])
