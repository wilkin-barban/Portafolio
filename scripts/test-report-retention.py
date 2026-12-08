from pathlib import Path
import runpy
import unittest

R = runpy.run_path(str(Path(__file__).with_name("report-retention.py")))


def image(char):
    return "sha256:" + char * 64


def row(img=image("a"), health="healthy", project="portafolio", service="portfolio"):
    return "\t".join(("/portfolio-web", "1" * 64, img, "running", health,
                      project, service, "2" * 64))


def refs(*items):
    return "\n".join(f"{R['REPO']}\t{tag}\t{img}" for tag, img in items)


def fake(first, images, second=None, later=None):
    states = iter((first, first if second is None else second))
    tags = iter((images, images if later is None else later))

    def run(*args):
        if args[:2] == ("container", "inspect") and args[-1] == "portfolio-web":
            return next(states)
        if args[:2] == ("image", "ls") and "reference=portafolio-portfolio:*" in args:
            return next(tags)
        raise AssertionError(f"unexpected Docker command: {args}")

    return run


class RetentionTests(unittest.TestCase):
    def test_one_active_build_is_not_history(self):
        result = R["collect"](run=fake(row(), refs(("latest", image("a")))))
        self.assertEqual(result["current"]["tags"], ["latest"])
        self.assertEqual(result["previous_observed_images"], [])
        self.assertEqual(result["older_images_for_review_only"], [])
        self.assertFalse(result["deletion_enabled"])

    def test_distinct_ids_and_non_policy_alias(self):
        tags = refs(
            ("retention-20261208T100000Z", image("a")), ("retention-20261207T100000Z", image("b")),
            ("retention-20261206T100000Z", image("b")), ("retention-20261205T100000Z", image("c")),
            ("keep-manually", image("c")), ("retention-20260230T100000Z", image("c")),
        ) + "\nnginx\tlatest\t" + image("d")
        result = R["collect"](1, fake(row(), tags))
        self.assertEqual([x["image_id"] for x in result["previous_observed_images"]], [image("b")])
        self.assertEqual(result["older_images_for_review_only"][0]["image_id"], image("c"))
        self.assertTrue(result["older_images_for_review_only"][0]["has_non_policy_alias"])
        self.assertEqual(len(result["duplicate_or_active_policy_tags"]), 2)
        self.assertEqual(result["non_policy_tags_preserved"], ["keep-manually", "retention-20260230T100000Z"])

    def test_live_id_is_not_latest(self):
        tags = refs(("latest", image("b")), ("retention-20261208T100000Z", image("a")))
        self.assertEqual(R["collect"](run=fake(row(), tags))["current"]["image_id"], image("a"))

    def test_refuses_unhealthy_or_incorrect_identity(self):
        for value in (row(health="starting"), row(project="other"), row(service="nginx"), row(img="bad")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                R["collect"](run=fake(value, ""))

    def test_refuses_drift_in_container_or_refs(self):
        one, two = refs(("latest", image("a"))), refs(("latest", image("b")))
        for run in (fake(row(), one, second=row(image("b"))), fake(row(), one, later=two)):
            with self.assertRaisesRegex(ValueError, "Cambió el inventario"):
                R["collect"](run=run)

    def test_refuses_conflicting_refs(self):
        tags = refs(("latest", image("a")), ("latest", image("b")))
        with self.assertRaisesRegex(ValueError, "ambiguo"):
            R["collect"](run=fake(row(), tags))

    def test_no_tags_is_not_reclaimable(self):
        result = R["collect"](run=fake(row(), ""))
        self.assertEqual(result["current"]["tags"], [])
        self.assertEqual(result["older_images_for_review_only"], [])


if __name__ == "__main__":
    unittest.main()
