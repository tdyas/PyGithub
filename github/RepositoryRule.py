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


class RepositoryRule(NonCompletableGithubObject):
    """
    This class represents a single entry of a ruleset's ``rules`` array.

    GitHub returns a heterogeneous list of rule objects discriminated by ``type``
    (for example ``creation``, ``deletion``, ``pull_request``,
    ``required_status_checks``, ``branch_name_pattern``). The shape of the
    ``parameters`` object varies per ``type``; it is exposed here as a raw dict
    so callers can read and round-trip any rule kind without needing per-type
    subclasses.

    The reference can be found here
    https://docs.github.com/en/rest/repos/rules

    The OpenAPI schema can be found at

    - /components/schemas/repository-rule

    """

    def _initAttributes(self) -> None:
        self._type: Attribute[str] = NotSet
        self._parameters: Attribute[dict[str, Any]] = NotSet
        self._ruleset_source_type: Attribute[str] = NotSet
        self._ruleset_source: Attribute[str] = NotSet
        self._ruleset_id: Attribute[int] = NotSet

    def __repr__(self) -> str:
        return self.get__repr__({"type": self._type.value})

    @property
    def type(self) -> str:
        return self._type.value

    @property
    def parameters(self) -> dict[str, Any]:
        return self._parameters.value

    @property
    def ruleset_source_type(self) -> str:
        return self._ruleset_source_type.value

    @property
    def ruleset_source(self) -> str:
        return self._ruleset_source.value

    @property
    def ruleset_id(self) -> int:
        return self._ruleset_id.value

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        if "type" in attributes:  # pragma no branch
            self._type = self._makeStringAttribute(attributes["type"])
        if "parameters" in attributes:  # pragma no branch
            self._parameters = self._makeDictAttribute(attributes["parameters"])
        if "ruleset_source_type" in attributes:  # pragma no branch
            self._ruleset_source_type = self._makeStringAttribute(attributes["ruleset_source_type"])
        if "ruleset_source" in attributes:  # pragma no branch
            self._ruleset_source = self._makeStringAttribute(attributes["ruleset_source"])
        if "ruleset_id" in attributes:  # pragma no branch
            self._ruleset_id = self._makeIntAttribute(attributes["ruleset_id"])
