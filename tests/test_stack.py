from aiogram.fsm.state import State

from aiogram_dialog.api.entities import stack


def test_push_with_repeated_id(monkeypatch):
    dialog_stack = stack.Stack()
    state = State()
    # Start at the largest six-character ID to exercise wraparound.
    monkeypatch.setattr(stack, "new_int_id", lambda: 62**6 - 1)

    for _ in range(100):
        dialog_stack.push(state, None)

    assert len(set(dialog_stack.intents)) == 100
    assert all(len(intent_id) <= 6 for intent_id in dialog_stack.intents)
