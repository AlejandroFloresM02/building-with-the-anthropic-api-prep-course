from anthropic import Anthropic
from anthropic.types import Message


class Claude:
    def __init__(self, model: str):
        self.client = Anthropic()
        self.model = model

    def add_user_message(self, messages: list, message):
        user_message = {
            "role": "user",
            "content": message.content
            if isinstance(message, Message)
            else message,
        }
        messages.append(user_message)

    def add_assistant_message(self, messages: list, message):
        assistant_message = {
            "role": "assistant",
            "content": message.content
            if isinstance(message, Message)
            else message,
        }
        messages.append(assistant_message)

    def text_from_message(self, message: Message):
        if message.stop_reason == "refusal":
            return "[Claude declined to answer this request.]"
        return "\n".join(
            [block.text for block in message.content if block.type == "text"]
        )

    def chat(
        self,
        messages,
        system=None,
        stop_sequences=[],
        tools=None,
        effort="high",
    ) -> Message:
        # Claude Sonnet 5.5: thinking is adaptive (budget_tokens and
        # non-default temperature return a 400); depth is set with effort.
        params = {
            "model": self.model,
            "max_tokens": 16000,
            "messages": messages,
            "stop_sequences": stop_sequences,
            "thinking": {"type": "adaptive"},
            # anthropic 0.51 predates output_config, so send it as raw body
            "extra_body": {"output_config": {"effort": effort}},
        }

        if tools:
            params["tools"] = tools

        if system:
            params["system"] = system

        message = self.client.messages.create(**params)
        return message
