import os

DEFAULTS = {"anthropic": "claude-sonnet-4-6", "openai": "gpt-4o"}


def llm_json(
    system: str,
    user: str,
    *,
    model: str | None = None,
    temperature: float = 0,
    max_tokens: int = 4000,
) -> str:
    if os.environ.get("ANTHROPIC_API_KEY"):
        import anthropic

        resp = anthropic.Anthropic().messages.create(
            model=model or DEFAULTS["anthropic"],
            max_tokens=max_tokens,
            temperature=temperature,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
        return resp.content[0].text
    if os.environ.get("OPENAI_API_KEY"):
        import openai

        resp = openai.OpenAI().chat.completions.create(
            model=model or DEFAULTS["openai"],
            temperature=temperature,
            max_tokens=max_tokens,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
        )
        return resp.choices[0].message.content
    raise SystemExit("Set ANTHROPIC_API_KEY or OPENAI_API_KEY")


def llm_structured(
    system: str,
    user: str,
    schema: dict,
    *,
    model: str | None = None,
    temperature: float = 0,
    max_tokens: int = 6000,
) -> dict:
    if os.environ.get("ANTHROPIC_API_KEY"):
        import anthropic

        resp = anthropic.Anthropic().messages.create(
            model=model or DEFAULTS["anthropic"],
            max_tokens=max_tokens,
            temperature=temperature,
            system=system,
            tools=[
                {
                    "name": "emit",
                    "description": "Return the structured audit.",
                    "input_schema": schema,
                }
            ],
            tool_choice={"type": "tool", "name": "emit"},
            messages=[{"role": "user", "content": user}],
        )
        return next(b.input for b in resp.content if b.type == "tool_use")
    if os.environ.get("OPENAI_API_KEY"):
        import json

        import openai

        resp = openai.OpenAI().chat.completions.create(
            model=model or DEFAULTS["openai"],
            temperature=temperature,
            max_tokens=max_tokens,
            response_format={
                "type": "json_schema",
                "json_schema": {"name": "audit", "strict": True, "schema": schema},
            },
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
        )
        return json.loads(resp.choices[0].message.content)
    raise SystemExit("Set ANTHROPIC_API_KEY or OPENAI_API_KEY")
