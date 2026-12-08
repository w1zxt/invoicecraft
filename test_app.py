from app import render
def test_quote():
    result=render({"client":"<test>","items":[{"name":"Work","quantity":2,"price":"12.50"}]})
    assert "25.00 RUB" in result
    assert "&lt;test&gt;" in result
