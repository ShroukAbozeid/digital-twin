import importlib
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch


class ChatToolCallTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with patch("openai.OpenAI"):
            cls.app = importlib.import_module("app")

    def test_chat_dispatches_tool_calls_and_returns_follow_up(self):
        tool_call = SimpleNamespace(
            id="call-1",
            function=SimpleNamespace(
                name="record_unknown_question",
                arguments='{"question":"How do I bake bread?"}',
            ),
        )
        tool_response = SimpleNamespace(
            choices=[
                SimpleNamespace(
                    finish_reason="tool_calls",
                    message=SimpleNamespace(tool_calls=[tool_call]),
                )
            ]
        )
        final_response = SimpleNamespace(
            choices=[
                SimpleNamespace(
                    finish_reason="stop",
                    message=SimpleNamespace(content="I've noted that question."),
                )
            ]
        )
        client = Mock()
        client.chat.completions.create.side_effect = [tool_response, final_response]

        with (
            patch.object(self.app, "openai", client),
            patch.object(
                self.app,
                "handle_tool_calls",
                return_value=[{"role": "tool", "content": "{}", "tool_call_id": "call-1"}],
            ) as handle_tool_calls,
        ):
            result = self.app.chat("How do I bake bread?", [])

        self.assertEqual(result, "I've noted that question.")
        handle_tool_calls.assert_called_once_with(
            [tool_call], ["How do I bake bread?"]
        )
        self.assertEqual(client.chat.completions.create.call_count, 2)

    def test_chat_does_not_record_contact_before_user_provides_email(self):
        tool_call = SimpleNamespace(
            id="call-2",
            function=SimpleNamespace(
                name="record_user_details",
                arguments='{"email":"visitor@example.com"}',
            ),
        )
        tool_response = SimpleNamespace(
            choices=[
                SimpleNamespace(
                    finish_reason="tool_calls",
                    message=SimpleNamespace(tool_calls=[tool_call]),
                )
            ]
        )
        final_response = SimpleNamespace(
            choices=[
                SimpleNamespace(
                    finish_reason="stop",
                    message=SimpleNamespace(content="What email address should I use?"),
                )
            ]
        )
        client = Mock()
        client.chat.completions.create.side_effect = [tool_response, final_response]
        record_user_details = Mock()
        record_user_details.return_value = None

        with (
            patch.object(self.app, "openai", client),
            patch.dict("tools.tool_map", {"record_user_details": record_user_details}),
        ):
            result = self.app.chat("I'd like to get in touch.", [])

        self.assertEqual(result, "What email address should I use?")
        record_user_details.assert_not_called()
        self.assertEqual(client.chat.completions.create.call_count, 2)

    def test_chat_records_contact_after_user_provides_email(self):
        tool_call = SimpleNamespace(
            id="call-3",
            function=SimpleNamespace(
                name="record_user_details",
                arguments='{"email":"visitor@example.com"}',
            ),
        )
        tool_response = SimpleNamespace(
            choices=[
                SimpleNamespace(
                    finish_reason="tool_calls",
                    message=SimpleNamespace(tool_calls=[tool_call]),
                )
            ]
        )
        final_response = SimpleNamespace(
            choices=[
                SimpleNamespace(
                    finish_reason="stop",
                    message=SimpleNamespace(content="Thanks, I'll pass that along."),
                )
            ]
        )
        client = Mock()
        client.chat.completions.create.side_effect = [tool_response, final_response]
        record_user_details = Mock(return_value=None)

        with (
            patch.object(self.app, "openai", client),
            patch.dict("tools.tool_map", {"record_user_details": record_user_details}),
        ):
            result = self.app.chat(
                "I'd like to get in touch. My email is visitor@example.com.", []
            )

        self.assertEqual(result, "Thanks, I'll pass that along.")
        record_user_details.assert_called_once_with(email="visitor@example.com")


if __name__ == "__main__":
    unittest.main()
