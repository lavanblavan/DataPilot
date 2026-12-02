from tools.sql_tools import validate_sql


def test_validate_sql_select_only():
    ok, err = validate_sql("SELECT 1")
    assert ok and err is None


def test_validate_sql_rejects_insert():
    ok, err = validate_sql("INSERT INTO t VALUES (1)")
    assert not ok and err