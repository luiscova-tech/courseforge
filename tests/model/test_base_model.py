from uuid import UUID

import pytest

from courseforge.model.base import BaseModel


def test_base_model_generates_a_valid_uuid():
    """
    Every model should automatically receive
    a valid UUID identifier.
    """

    model = BaseModel()

    assert isinstance(model.id, UUID)


def test_base_model_metadata_defaults_to_empty_dict():
    """
    Metadata should always exist, even if the
    user doesn't provide any.
    """

    model = BaseModel()

    assert model.metadata == {}


def test_base_model_can_store_metadata():
    """
    Arbitrary metadata should be preserved.
    """

    model = BaseModel(
        metadata={
            "difficulty": "Introductory",
            "author": "Luis",
        }
    )

    assert model.metadata["difficulty"] == "Introductory"
    assert model.metadata["author"] == "Luis"


def test_two_models_have_different_ids():
    """
    Every model should have a unique identifier.
    """

    first = BaseModel()
    second = BaseModel()

    assert first.id != second.id