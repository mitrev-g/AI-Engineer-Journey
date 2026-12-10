from debug_me import make_batches
import pytest

def test_debug_me():
    texts = [f"doc{i}" for i in range(7)]
    batches = make_batches(texts, 3)
    assert batches == [["doc0", "doc1", "doc2"], ["doc3", "doc4", "doc5"], ["doc6"]]
    