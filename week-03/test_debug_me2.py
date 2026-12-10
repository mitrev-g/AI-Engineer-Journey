from debug_me2 import add_message
import pytest

def test_debug_me2():
    chat1 = add_message("Hi from 1")
    chat2 = add_message("Hi from 2")
    assert chat1 == ["Hi from 1"]
    assert chat2 == ["Hi from 2"]