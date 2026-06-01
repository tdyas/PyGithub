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

from typing import Any

from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet


class RulesetConditions(NonCompletableGithubObject):
    """
    This class represents the conditions block of a repository or organization ruleset.

    GitHub's conditions schema is heterogeneous: repository-level rulesets use ``ref_name`` only,
    while organization-level rulesets may additionally include ``repository_name``,
    ``repository_id``, or ``repository_property``. To keep this class consistent across both
    scopes, each top-level condition group is exposed as a raw dict via ``_makeDictAttribute``.

    The reference can be found here
    https://docs.github.com/en/rest/repos/rules

    The OpenAPI schema can be found at

    - /components/schemas/repository-ruleset-conditions

    """

    def _initAttributes(self) -> None:
        self._ref_name: Attribute[dict[str, Any]] = NotSet
        self._repository_name: Attribute[dict[str, Any]] = NotSet
        self._repository_id: Attribute[dict[str, Any]] = NotSet
        self._repository_property: Attribute[dict[str, Any]] = NotSet

    def __repr__(self) -> str:
        return self.get__repr__({})

    @property
    def ref_name(self) -> dict[str, Any]:
        return self._ref_name.value

    @property
    def repository_name(self) -> dict[str, Any]:
        return self._repository_name.value

    @property
    def repository_id(self) -> dict[str, Any]:
        return self._repository_id.value

    @property
    def repository_property(self) -> dict[str, Any]:
        return self._repository_property.value

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        if "ref_name" in attributes:  # pragma no branch
            self._ref_name = self._makeDictAttribute(attributes["ref_name"])
        if "repository_name" in attributes:  # pragma no branch
            self._repository_name = self._makeDictAttribute(attributes["repository_name"])
        if "repository_id" in attributes:  # pragma no branch
            self._repository_id = self._makeDictAttribute(attributes["repository_id"])
        if "repository_property" in attributes:  # pragma no branch
            self._repository_property = self._makeDictAttribute(attributes["repository_property"])
