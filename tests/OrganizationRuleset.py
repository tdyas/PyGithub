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

import github

from . import Framework


class OrganizationRuleset(Framework.TestCase):
    def setUp(self):
        super().setUp()
        with self.replayData("Organization.setUp.txt"):
            self.org = self.g.get_organization("BeaverSoftware")

    def testGetRulesets(self):
        rulesets = list(self.org.get_rulesets())
        self.assertEqual(len(rulesets), 1)
        self.assertEqual(rulesets[0].id, 7)
        self.assertEqual(rulesets[0].name, "org-wide-protection")
        self.assertEqual(rulesets[0].source_type, "Organization")
        self.assertEqual(rulesets[0].source, "BeaverSoftware")

    def testGetRuleset(self):
        ruleset = self.org.get_ruleset(7)
        self.assertIsInstance(ruleset, github.Ruleset.Ruleset)
        self.assertEqual(ruleset.id, 7)
        self.assertEqual(ruleset.name, "org-wide-protection")
        self.assertEqual(ruleset.source_type, "Organization")
        self.assertEqual(ruleset.source, "BeaverSoftware")
        self.assertEqual(ruleset.target, "branch")
        self.assertEqual(ruleset.conditions.repository_name, {"include": ["*"], "exclude": ["archived"]})

    def testCreateRuleset(self):
        ruleset = self.org.create_ruleset(
            name="org-wide-protection",
            enforcement="active",
            target="branch",
            conditions={
                "ref_name": {"include": ["refs/heads/main"], "exclude": []},
                "repository_name": {"include": ["*"], "exclude": ["archived"]},
            },
            rules=[{"type": "deletion"}],
        )
        self.assertEqual(ruleset.id, 7)
        self.assertEqual(ruleset.name, "org-wide-protection")

    def testEditRuleset(self):
        ruleset = self.org.get_ruleset(7)
        ruleset.edit(enforcement="evaluate")
        self.assertEqual(ruleset.enforcement, "evaluate")

    def testDeleteRuleset(self):
        ruleset = self.org.get_ruleset(7)
        ruleset.delete()
