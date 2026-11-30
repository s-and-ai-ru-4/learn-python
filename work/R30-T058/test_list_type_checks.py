"""
Focused checks for test_list_type in src/data_types/test_lists.py.
Inputs and expected outputs are hand-calculated literals.
Every assertion cites the source line establishing the precondition.
"""
import pytest
from src.data_types.test_lists import test_list_type


class TestListTypeBehavior:
    """Verify anchor, neighboring, failure/absent-result, and post-failure behavior."""

    def test_existing_test_list_type_passes(self):
        """Run the named module's test_list_type directly."""
        # Precondition: src/data_types/test_lists.py line 17 defines test_list_type()
        result = test_list_type()
        assert result is None, (
            "test_list_type() should return None after all assertions pass; "
            "precondition: src/data_types/test_lists.py line 17"
        )

    def test_anchor_and_neighboring_indexing(self):
        """Anchor inputs and one neighboring supported input with hand-calculated outputs."""
        squares = [1, 4, 9, 16, 25]

        # Anchors from test_list_type (lines 23-31)
        assert isinstance(squares, list), "precondition: test_lists.py line 25 — squares is a list"
        assert squares[0] == 1, "precondition: test_lists.py line 29 — index 0 is 1"
        assert squares[-1] == 25, "precondition: test_lists.py line 31 — index -1 is 25"

        # Neighboring supported input (index 1 -> 4)
        assert squares[1] == 4, (
            "squares[1] should be 4; "
            "precondition: test_lists.py line 23 squares = [1, 4, 9, 16, 25] (0-based indexing)"
        )

    def test_failure_branch_and_recovery(self):
        """Smallest out-of-bounds index raises IndexError; state remains valid afterwards."""
        squares = [1, 4, 9, 16, 25]

        # Smallest positive out-of-bounds index for a 5-element list is 5 (line 35)
        with pytest.raises(IndexError):
            _ = squares[5]

        # Total absent-result slice returns empty list (line 36)
        assert squares[5:] == [], (
            "squares[5:] should return [] for out-of-range slice; "
            "precondition: test_lists.py line 32 — slicing returns a new list"
        )

        # Caller-owned state remains valid and subsequent valid call succeeds (lines 39-40)
        assert squares == [1, 4, 9, 16, 25], (
            "squares must remain unmutated after IndexError; "
            "precondition: test_lists.py line 23"
        )
        assert squares[2] == 9, (
            "ordinary valid indexing squares[2] == 9 must succeed after IndexError; "
            "precondition: test_lists.py line 23"
        )
