# Documentation: libs/core/tests/unit_tests/utils/test_pydantic.py

## File Metadata
- **Path**: `libs/core/tests/unit_tests/utils/test_pydantic.py`
- **Type**: .py
- **Size**: 5067 bytes (4.95 KB)
- **Lines**: 189
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Test for some custom pydantic decorators."""

import sys
import warnings
from typing import Any

import pytest
from pydantic import BaseModel, ConfigDict, Field
from pydantic.v1 import BaseModel as BaseModelV1

from langchain_core.utils.pydantic import (
    _create_subset_model_v2,
    create_model_v2,
    get_fields,
    is_basemodel_instance,
    is_basemodel_subclass,
    pre_init,
)


def test_pre_init_decorator() -> None:
    class Foo(BaseModel):
        x: int = 5
        y: int

        @pre_init
        def validator(cls, v: dict[str, Any]) -> dict[str, Any]:
            v["y"] = v["x"] + 1
            return v

    # Type ignore initialization b/c y is marked as required
    foo = Foo()  # type: ignore[call-arg]
    assert foo.y == 6
    foo = Foo(x=10)  # type: ignore[call-arg]
    assert foo.y == 11


def test_pre_init_decorator_with_more_defaults() -> None:
    class Foo(BaseModel):
        a: int = 1
        b: int | None = None
        c: int = Field(default=2)
        d: int = Field(default_factory=lambda: 3)

        @pre_init
        def validator(cls, v: dict[str, Any]) -> dict[str, Any]:
            assert v["a"] == 1
            assert v["b"] is None
            assert v["c"] == 2
            assert v["d"] == 3
            return v

    # Try to create an instance of Foo
    Foo()


def test_with_aliases() -> None:
    class Foo(BaseModel):
        x: int = Field(default=1, alias="y")
        z: int

        model_config = ConfigDict(
            populate_by_name=True,
        )

        @pre_init
        def validator(cls, v: dict[str, Any]) -> dict[str, Any]:
            v["z"] = v["x"]
            return v

    # Based on defaults
    # z is required
    foo = Foo()  # type: ignore[call-arg]
    assert foo.x == 1
    assert foo.z == 1

    # Based on field name
    # z is required
    foo = Foo(x=2)  # type: ignore[call-arg]
    assert foo.x == 2
    assert foo.z == 2

    # Based on alias
    # z is required
    foo = Foo(y=2)  # type: ignore[call-arg]
    assert foo.x == 2
    assert foo.z == 2


def test_is_basemodel_subclass() -> None:
    """Test pydantic."""
    assert is_basemodel_subclass(BaseModel)
    assert is_basemodel_subclass(BaseModelV1)


def test_is_basemodel_instance() -> None:
    """Test pydantic."""

    class Foo(BaseModel):
        x: int

    assert is_basemodel_instance(Foo(x=5))

    class Bar(BaseModelV1):
        x: int

    assert is_basemodel_instance(Bar(x=5))


def test_with_field_metadata() -> None:
    """Test pydantic with field metadata."""

    class Foo(BaseModel):
        x: list[int] = Field(
            description="List of integers", min_length=10, max_length=15
        )

    subset_model = _create_subset_model_v2("Foo", Foo, ["x"])
    assert subset_model.model_json_schema() == {
        "properties": {
            "x": {
                "description": "List of integers",
                "items": {"type": "integer"},
                "maxItems": 15,
                "minItems": 10,
                "title": "X",
                "type": "array",
            }
        },
        "required": ["x"],
        "title": "Foo",
        "type": "object",
    }


def test_fields_pydantic_v2_proper() -> None:
    class Foo(BaseModel):
        x: int

    fields = get_fields(Foo)
    assert fields == {"x": Foo.model_fields["x"]}


@pytest.mark.skipif(
    sys.version_info >= (3, 14),
    reason="pydantic.v1 namespace not supported with Python 3.14+",
)
def test_fields_pydantic_v1_from_2() -> None:
    class Foo(BaseModelV1):
        x: int

    fields = get_fields(Foo)
    assert fields == {"x": Foo.__fields__["x"]}


def test_create_model_v2() -> None:
    """Test that create model v2 works as expected."""
    with warnings.catch_warnings(record=True) as record:
        warnings.simplefilter("always")  # Cause all warnings to always be triggered
        foo = create_model_v2("Foo", field_definitions={"a": (int, None)})
        foo.model_json_schema()

    assert list(record) == []

    # schema is used by pydantic, but OK to re-use
    with warnings.catch_warnings(record=True) as record:
        warnings.simplefilter("always")  # Cause all warnings to always be triggered
        foo = create_model_v2("Foo", field_definitions={"schema": (int, None)})
        foo.model_json_schema()

    assert list(record) == []

    # From protected namespaces, but definitely OK to use.
    with warnings.catch_warnings(record=True) as record:
        warnings.simplefilter("always")  # Cause all warnings to always be triggered
        foo = create_model_v2("Foo", field_definitions={"model_id": (int, None)})
        foo.model_json_schema()

    assert list(record) == []

    with warnings.catch_warnings(record=True) as record:
        warnings.simplefilter("always")  # Cause all warnings to always be triggered
        # Verify that we can use non-English characters
        field_name = "もしもし"
        foo = create_model_v2("Foo", field_definitions={field_name: (int, None)})
        foo.model_json_schema()

    assert list(record) == []

```

---

## High-Level Overview

**Module Description:**
Test for some custom pydantic decorators.

**Summary:**
- **Imports**: 14 modules/functions imported
- **Classes**: 8 class definitions
- **Functions**: 12 function definitions

---

## Detailed Walkthrough

### Classes

#### `Foo` (line 22)

**Methods**: `validator`

#### `Foo` (line 39)

**Methods**: `validator`

#### `Foo` (line 58)

**Methods**: `validator`

#### `Foo` (line 99)

#### `Bar` (line 104)

#### `Foo` (line 113)

#### `Foo` (line 137)

#### `Foo` (line 149)

### Functions

#### `test_pre_init_decorator()` (line 21)

#### `test_pre_init_decorator_with_more_defaults()` (line 38)

#### `test_with_aliases()` (line 57)

#### `test_is_basemodel_subclass()` (line 90)

Test pydantic.

#### `test_is_basemodel_instance()` (line 96)

Test pydantic.

#### `test_with_field_metadata()` (line 110)

Test pydantic with field metadata.

#### `test_fields_pydantic_v2_proper()` (line 136)

#### `test_fields_pydantic_v1_from_2()` (line 148)

#### `test_create_model_v2()` (line 156)

Test that create model v2 works as expected.

#### `validator(cls, v)` (line 27)

#### `validator(cls, v)` (line 46)

#### `validator(cls, v)` (line 67)

### Dependencies

**Imported modules:**
- `langchain_core.utils.pydantic._create_subset_model_v2`
- `langchain_core.utils.pydantic.create_model_v2`
- `langchain_core.utils.pydantic.get_fields`
- `langchain_core.utils.pydantic.is_basemodel_instance`
- `langchain_core.utils.pydantic.is_basemodel_subclass`
- `langchain_core.utils.pydantic.pre_init`
- `pydantic.BaseModel`
- `pydantic.ConfigDict`
- `pydantic.Field`
- `pydantic.v1.BaseModel`
- `pytest`
- `sys`
- `typing.Any`
- `warnings`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/core/tests/unit_tests/utils/test_pydantic.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
