# Project Rules: mini-agent-harness

## Hard Constraints
- Do NOT use LangChain, LangGraph, CrewAI, or any high-level agent framework. Use raw vendor SDK (`anthropic` or `google-genai`) + `pydantic` + `httpx` only.
- Keep every Python file under 300 lines. Favor clean, readable, small modules over clever abstractions.
- Strict Port/Adapter separation: `core/` and `tools/` must NEVER import from `adapters/`. They only depend on `ports/` Protocols.
- Fail-closed security: every tool declares `is_read_only` and `is_concurrency_safe` (default False). Every file path must pass `Path.resolve(strict=False).relative_to(sandbox_root)`.
- Every milestone MUST include unit tests using `pytest` before moving on.
- Never fabricate benchmark numbers or fake API responses in experiment reports; all experiment tables must come from real scripts.
