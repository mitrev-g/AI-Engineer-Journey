from ex4_pipeline import TextStep, Truncate, StripPunctuation, Lowercase, Pipeline, CollapseWhitespace
import pytest

def test_textstep_init_error():
    with pytest.raises(TypeError):
        TextStep()

def test_lowercase():
    step = Lowercase()
    assert step.apply("Hello WORLD") == "hello world"

def test_strip_punctuation():
    step = StripPunctuation()
    assert step.apply("Hello, there!!!") == "Hello there"

def test_collapse_whitespaces():
    step = CollapseWhitespace()
    assert step.apply("  a \n\t b  ") == "a b"

def test_truncate_max_error():
    with pytest.raises(ValueError):
        Truncate(max_chars=0)

def test_truncate_error_bool():
    with pytest.raises(TypeError):
        Truncate(max_chars=True)

def test_truncate_error_float():
    with pytest.raises(TypeError):
        Truncate(max_chars=1.5)

def test_truncate():
    step = Truncate(3)
    assert step.apply("hello") == "hel"
    step = Truncate(5)
    assert step.apply("hello world") == "hello"

def test_incomplete_text_step():
    class IncompleteStep(TextStep):
        pass
    with pytest.raises(TypeError):
        incmpl = IncompleteStep()

def test_lowercase_repr():
    assert repr(Lowercase()) == "Lowercase()"
    assert repr(Truncate(5)) == "Truncate(max_chars=5)"

def test_truncate_short():
    step = Truncate(11)
    assert step.apply("hi") == "hi"

STEPS = [Lowercase(), Truncate(5), StripPunctuation(), CollapseWhitespace()]

@pytest.mark.parametrize("fn", STEPS)
def test_steps_param(fn):
    res = fn.apply("")
    assert res == ""
    assert isinstance(res, str)