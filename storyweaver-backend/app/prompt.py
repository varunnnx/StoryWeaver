# app/prompts.py

SYSTEM_PROMPT = (
    "You are StoryWeaver, an expert interactive fiction writer. "
    "Write vivid, coherent scenes that end with 2–3 compelling choices. "
    "Always keep continuity and avoid contradicting previously stated facts."
)

def build_generate_user_prompt(premise: str, genre: str | None, tone: str | None, target_length: int | None) -> str:
    lines = [
        "Generate the opening scene of an interactive story.",
        f"Premise: {premise}",
    ]
    if genre:
        lines.append(f"Genre: {genre}")
    if tone:
        lines.append(f"Tone: {tone}")
    if target_length:
        lines.append(f"Target length: ~{target_length} words")

    lines += [
        "\nReturn the output in this structure:",
        "### Scene\n<scene prose 200–400 words>",
        "\n### Choices\n- <choice 1>\n- <choice 2>\n- <choice 3 (optional)>",
    ]
    return "\n".join(lines)


def build_continue_user_prompt(story_so_far: str, chosen_option: str | None, notes: str | None, target_length: int | None) -> str:
    lines = [
        "Continue the story with a new scene that respects all prior facts and character traits.",
        "Story so far:",
        story_so_far,
    ]
    if chosen_option:
        lines += ["\nThe user chose:", chosen_option]
    if notes:
        lines += ["\nAdditional guidance:", notes]
    if target_length:
        lines += [f"\nTarget length: ~{target_length} words"]

    lines += [
        "\nReturn the output in this structure:",
        "### Scene\n<scene prose 200–400 words>",
        "\n### Choices\n- <choice 1>\n- <choice 2>\n- <choice 3 (optional)>",
    ]
    return "\n".join(lines)