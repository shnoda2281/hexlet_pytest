# Тест основной функциональности (LIFO)
def test_stack():
    stack = []
    stack.append("one")
    stack.append("two")
    assert stack.pop() == "two"
    assert stack.pop() == "one"


# Тест на «пусто/не пусто»
def test_emptiness():
    stack = []
    assert not stack
    stack.append("one")
    assert bool(stack)        # эквивалент not not stack
    stack.pop()
    assert not stack


# Пограничный случай: pop() из пустого стека
import pytest

def test_pop_with_empty_stack():
    stack = []
    with pytest.raises(IndexError):
        stack.pop()
