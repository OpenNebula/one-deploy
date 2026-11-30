from ansible_collections.opennebula.deploy.plugins.module_utils.main import (
    match_address,
)


class TestModule:
    def tests(self):
        return {
            "match_address": match_address,
        }
