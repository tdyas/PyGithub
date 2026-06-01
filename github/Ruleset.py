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

from datetime import datetime
from typing import TYPE_CHECKING, Any

import github.RepositoryRule
import github.RulesetBypassActor
import github.RulesetConditions
from github.GithubObject import Attribute, CompletableGithubObject, NotSet, Opt, is_defined

if TYPE_CHECKING:
    from github.RepositoryRule import RepositoryRule
    from github.RulesetBypassActor import RulesetBypassActor
    from github.RulesetConditions import RulesetConditions


class Ruleset(CompletableGithubObject):
    """
    This class represents a GitHub repository or organization ruleset.

    The same class is used for rulesets returned from both repository-scoped and
    organization-scoped endpoints; only the ``self.url`` differs. ``edit()`` and
    ``delete()`` therefore work transparently against whichever endpoint produced
    the ruleset.

    The reference can be found here
    https://docs.github.com/en/rest/repos/rules and
    https://docs.github.com/en/rest/orgs/rules

    The OpenAPI schema can be found at

    - /components/schemas/repository-ruleset

    """

    def _initAttributes(self) -> None:
        self._url: Attribute[str] = NotSet
        self._id: Attribute[int] = NotSet
        self._name: Attribute[str] = NotSet
        self._target: Attribute[str] = NotSet
        self._source_type: Attribute[str] = NotSet
        self._source: Attribute[str] = NotSet
        self._enforcement: Attribute[str] = NotSet
        self._node_id: Attribute[str] = NotSet
        self._current_user_can_bypass: Attribute[str] = NotSet
        self._bypass_actors: Attribute[list[RulesetBypassActor]] = NotSet
        self._conditions: Attribute[RulesetConditions] = NotSet
        self._rules: Attribute[list[RepositoryRule]] = NotSet
        self._created_at: Attribute[datetime] = NotSet
        self._updated_at: Attribute[datetime] = NotSet
        self._links: Attribute[dict[str, Any]] = NotSet

    def __repr__(self) -> str:
        return self.get__repr__({"id": self._id.value, "name": self._name.value})

    @property
    def id(self) -> int:
        self._completeIfNotSet(self._id)
        return self._id.value

    @property
    def name(self) -> str:
        self._completeIfNotSet(self._name)
        return self._name.value

    @property
    def target(self) -> str:
        self._completeIfNotSet(self._target)
        return self._target.value

    @property
    def source_type(self) -> str:
        self._completeIfNotSet(self._source_type)
        return self._source_type.value

    @property
    def source(self) -> str:
        self._completeIfNotSet(self._source)
        return self._source.value

    @property
    def enforcement(self) -> str:
        self._completeIfNotSet(self._enforcement)
        return self._enforcement.value

    @property
    def node_id(self) -> str:
        self._completeIfNotSet(self._node_id)
        return self._node_id.value

    @property
    def current_user_can_bypass(self) -> str:
        self._completeIfNotSet(self._current_user_can_bypass)
        return self._current_user_can_bypass.value

    @property
    def bypass_actors(self) -> list[RulesetBypassActor]:
        self._completeIfNotSet(self._bypass_actors)
        return self._bypass_actors.value

    @property
    def conditions(self) -> RulesetConditions:
        self._completeIfNotSet(self._conditions)
        return self._conditions.value

    @property
    def rules(self) -> list[RepositoryRule]:
        self._completeIfNotSet(self._rules)
        return self._rules.value

    @property
    def created_at(self) -> datetime:
        self._completeIfNotSet(self._created_at)
        return self._created_at.value

    @property
    def updated_at(self) -> datetime:
        self._completeIfNotSet(self._updated_at)
        return self._updated_at.value

    @property
    def links(self) -> dict[str, Any]:
        self._completeIfNotSet(self._links)
        return self._links.value

    def edit(
        self,
        name: Opt[str] = NotSet,
        target: Opt[str] = NotSet,
        enforcement: Opt[str] = NotSet,
        bypass_actors: Opt[list[dict[str, Any]]] = NotSet,
        conditions: Opt[dict[str, Any]] = NotSet,
        rules: Opt[list[dict[str, Any]]] = NotSet,
    ) -> Ruleset:
        """
        :calls: `PUT /repos/{owner}/{repo}/rulesets/{ruleset_id} <https://docs.github.com/en/rest/repos/rules#update-a-repository-ruleset>`_
        :calls: `PUT /orgs/{org}/rulesets/{ruleset_id} <https://docs.github.com/en/rest/orgs/rules#update-an-organization-repository-ruleset>`_
        """
        assert name is NotSet or isinstance(name, str), name
        assert target is NotSet or isinstance(target, str), target
        assert enforcement is NotSet or isinstance(enforcement, str), enforcement
        assert bypass_actors is NotSet or isinstance(bypass_actors, list), bypass_actors
        assert conditions is NotSet or isinstance(conditions, dict), conditions
        assert rules is NotSet or isinstance(rules, list), rules
        put_parameters: dict[str, Any] = {}
        if is_defined(name):
            put_parameters["name"] = name
        if is_defined(target):
            put_parameters["target"] = target
        if is_defined(enforcement):
            put_parameters["enforcement"] = enforcement
        if is_defined(bypass_actors):
            put_parameters["bypass_actors"] = bypass_actors
        if is_defined(conditions):
            put_parameters["conditions"] = conditions
        if is_defined(rules):
            put_parameters["rules"] = rules
        headers, data = self._requester.requestJsonAndCheck("PUT", self.url, input=put_parameters)
        self._useAttributes(data)
        return self

    def delete(self) -> None:
        """
        :calls: `DELETE /repos/{owner}/{repo}/rulesets/{ruleset_id} <https://docs.github.com/en/rest/repos/rules#delete-a-repository-ruleset>`_
        :calls: `DELETE /orgs/{org}/rulesets/{ruleset_id} <https://docs.github.com/en/rest/orgs/rules#delete-an-organization-repository-ruleset>`_
        """
        self._requester.requestJsonAndCheck("DELETE", self.url)

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        if "id" in attributes:  # pragma no branch
            self._id = self._makeIntAttribute(attributes["id"])
        if "name" in attributes:  # pragma no branch
            self._name = self._makeStringAttribute(attributes["name"])
        if "target" in attributes:  # pragma no branch
            self._target = self._makeStringAttribute(attributes["target"])
        if "source_type" in attributes:  # pragma no branch
            self._source_type = self._makeStringAttribute(attributes["source_type"])
        if "source" in attributes:  # pragma no branch
            self._source = self._makeStringAttribute(attributes["source"])
        if "enforcement" in attributes:  # pragma no branch
            self._enforcement = self._makeStringAttribute(attributes["enforcement"])
        if "node_id" in attributes:  # pragma no branch
            self._node_id = self._makeStringAttribute(attributes["node_id"])
        if "current_user_can_bypass" in attributes:  # pragma no branch
            self._current_user_can_bypass = self._makeStringAttribute(attributes["current_user_can_bypass"])
        if "bypass_actors" in attributes:  # pragma no branch
            self._bypass_actors = self._makeListOfClassesAttribute(
                github.RulesetBypassActor.RulesetBypassActor,
                attributes["bypass_actors"],
            )
        if "conditions" in attributes:  # pragma no branch
            self._conditions = self._makeClassAttribute(
                github.RulesetConditions.RulesetConditions,
                attributes["conditions"],
            )
        if "rules" in attributes:  # pragma no branch
            self._rules = self._makeListOfClassesAttribute(
                github.RepositoryRule.RepositoryRule,
                attributes["rules"],
            )
        if "created_at" in attributes:  # pragma no branch
            self._created_at = self._makeDatetimeAttribute(attributes["created_at"])
        if "updated_at" in attributes:  # pragma no branch
            self._updated_at = self._makeDatetimeAttribute(attributes["updated_at"])
        if "_links" in attributes:  # pragma no branch
            self._links = self._makeDictAttribute(attributes["_links"])
        if "url" in attributes:
            self._url = self._makeStringAttribute(attributes["url"])
        elif isinstance(attributes.get("_links"), dict):
            self_link = attributes["_links"].get("self")
            if isinstance(self_link, dict) and isinstance(self_link.get("href"), str):
                self._url = self._makeStringAttribute(self_link["href"])
