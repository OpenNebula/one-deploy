import pathlib
import unittest

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[3]


def repository_includes(tasks):
    for task in tasks or []:
        include = task.get("ansible.builtin.include_role", {})
        if include.get("name") == "repository":
            yield task
        for section in ("block", "rescue", "always"):
            yield from repository_includes(task.get(section))


class TestRepositoryIncludes(unittest.TestCase):
    def test_roles_do_not_override_repos_enabled_from_inventory(self):
        callers = 0
        for path in sorted(ROOT.glob("roles/**/tasks/*.yml")):
            for task in repository_includes(yaml.safe_load(path.read_text())):
                callers += 1
                with self.subTest(path=str(path.relative_to(ROOT))):
                    self.assertNotIn("repos_enabled", task.get("vars", {}))
        self.assertGreater(callers, 0)
