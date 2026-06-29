"""Tests for the Act 0 slice. These pass today.

They are also the seed for the spec/test-first beat (Act 2): when you build
`label` and `classify`, you add tests like these FIRST, then let the agent
implement against them.
"""

from pathlib import Path

import pytest

from face_labeller.images import find_images


def _touch(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"")


def test_finds_images_recursively(tmp_path: Path) -> None:
    _touch(tmp_path / "b.jpg")
    _touch(tmp_path / "sub" / "a.png")
    _touch(tmp_path / "notes.txt")  # ignored

    found = find_images(tmp_path)

    assert {p.name for p in found} == {"a.png", "b.jpg"}


def test_results_are_sorted_by_path(tmp_path: Path) -> None:
    _touch(tmp_path / "z.jpg")
    _touch(tmp_path / "a.jpg")

    found = find_images(tmp_path)

    assert found == sorted(found)
    assert [p.name for p in found] == ["a.jpg", "z.jpg"]


def test_suffix_match_is_case_insensitive(tmp_path: Path) -> None:
    _touch(tmp_path / "LOUD.JPG")
    assert [p.name for p in find_images(tmp_path)] == ["LOUD.JPG"]


def test_missing_folder_raises(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        find_images(tmp_path / "nope")


def test_empty_folder_is_empty_list(tmp_path: Path) -> None:
    assert find_images(tmp_path) == []
