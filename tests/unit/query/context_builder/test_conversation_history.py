# Copyright (c) 2024 Microsoft Corporation.
# Licensed under the MIT License

from graphrag.query.context_builder.conversation_history import ConversationHistory


def test_system_turn_is_not_part_of_assistant_answer():
    history = ConversationHistory.from_list([
        {"role": "user", "content": "hello"},
        {"role": "system", "content": "switch locale"},
        {"role": "assistant", "content": "hi"},
    ])

    assert history.to_qa_turns()[0].get_answer_text() == "hi"
