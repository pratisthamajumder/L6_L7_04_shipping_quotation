from hypothesis import given, strategies as st
from processor import calculate_dimensional_weight, format_tracking_label, parse_package_manifest


@given(st.text() | st.none())
def test_calculate_dimensional_weight_no_crash(s):
    try:
        result = calculate_dimensional_weight(s)
    except Exception as e:
        assert False, f"calculate_dimensional_weight crashed with {type(e).__name__}: {e}"
    assert result is None or result >= 0


@given(st.text() | st.none())
def test_format_tracking_label_safe(s):
    try:
        result = format_tracking_label(s)
    except Exception as e:
        assert False, f"format_tracking_label crashed with {type(e).__name__}: {e}"
    assert result is None or isinstance(result, str)


@given(st.text() | st.none())
def test_parse_package_manifest_safe(s):
    try:
        result = parse_package_manifest(s)
    except Exception as e:
        assert False, f"parse_package_manifest crashed with {type(e).__name__}: {e}"
    assert result is None or isinstance(result, float)