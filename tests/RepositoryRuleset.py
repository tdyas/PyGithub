############################ Copyrights and license ############################
#                                                                              #
# Copyright 2026 Tom Dyas <tom.dyas@temporal.io>                               #
#                                                                              #
# This file is part of PyGithub.                                               #
# http://pygithub.readthedocs.io/                                              #
#                                                                              #
# PyGithub is free software: you can redistribute it and/or modify it under    #
# the terms of the GNU Lesser General Public License as published by the Free  #
# Software Foundation, either version 3 of the License, or (at your option)    #
# any later version.                                                           #
#                                                                              #
# PyGithub is distributed in the hope that it will be useful, but WITHOUT ANY  #
# WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS    #
# FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more #
# details.                                                                     #
#                                                                              #
# You should have received a copy of the GNU Lesser General Public License     #
# along with PyGithub. If not, see <http://www.gnu.org/licenses/>.             #
#                                                                              #
################################################################################

from __future__ import annotations

from datetime import datetime, timezone

import github

from . import Framework


class RepositoryRuleset(Framework.TestCase):
    def setUp(self):
        super().setUp()
        with self.replayData("Repository.setUp.txt"):
            self.repo = self.g.get_repo("PyGithub/PyGithub")

    def testGetRulesets(self):
        rulesets = list(self.repo.get_rulesets())
        self.assertEqual(len(rulesets), 1)
        self.assertEqual(rulesets[0].id, 42)
        self.assertEqual(rulesets[0].name, "main-protection")
        self.assertEqual(rulesets[0].target, "branch")
        self.assertEqual(rulesets[0].source_type, "Repository")
        self.assertEqual(rulesets[0].enforcement, "active")

    def testGetRuleset(self):
        ruleset = self.repo.get_ruleset(42)
        self.assertIsInstance(ruleset, github.Ruleset.Ruleset)
        self.assertEqual(ruleset.id, 42)
        self.assertEqual(ruleset.name, "main-protection")
        self.assertEqual(ruleset.target, "branch")
        self.assertEqual(ruleset.source_type, "Repository")
        self.assertEqual(ruleset.source, "PyGithub/PyGithub")
        self.assertEqual(ruleset.enforcement, "active")
        self.assertEqual(ruleset.node_id, "RRS_lADOAKxBpM4ABwAo")
        self.assertEqual(ruleset.current_user_can_bypass, "always")
        self.assertEqual(ruleset.created_at, datetime(2024, 6, 1, 12, 0, 0, tzinfo=timezone.utc))
        self.assertEqual(ruleset.updated_at, datetime(2024, 6, 2, 12, 0, 0, tzinfo=timezone.utc))
        self.assertEqual(ruleset.conditions.ref_name, {"include": ["refs/heads/main"], "exclude": []})
        self.assertEqual(len(ruleset.bypass_actors), 1)
        self.assertEqual(ruleset.bypass_actors[0].actor_id, 5)
        self.assertEqual(ruleset.bypass_actors[0].actor_type, "RepositoryRole")
        self.assertEqual(ruleset.bypass_actors[0].bypass_mode, "always")
        self.assertEqual(len(ruleset.rules), 2)
        self.assertEqual(ruleset.rules[0].type, "deletion")
        self.assertEqual(ruleset.rules[0].parameters, {})
        self.assertEqual(ruleset.rules[1].type, "pull_request")
        self.assertEqual(ruleset.rules[1].parameters["required_approving_review_count"], 2)

    def testCreateRuleset(self):
        ruleset = self.repo.create_ruleset(
            name="main-protection",
            enforcement="active",
            target="branch",
            conditions={"ref_name": {"include": ["refs/heads/main"], "exclude": []}},
            rules=[{"type": "deletion"}],
        )
        self.assertEqual(ruleset.id, 42)
        self.assertEqual(ruleset.name, "main-protection")
        self.assertEqual(ruleset.enforcement, "active")

    def testEditRuleset(self):
        ruleset = self.repo.get_ruleset(42)
        edited = ruleset.edit(enforcement="disabled")
        self.assertIs(edited, ruleset)
        self.assertEqual(ruleset.enforcement, "disabled")

    def testDeleteRuleset(self):
        ruleset = self.repo.get_ruleset(42)
        ruleset.delete()
