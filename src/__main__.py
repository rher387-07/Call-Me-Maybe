from parsing import parse_functions, build_prompt


def main() -> None:
    functions = parse_functions("data/input/functions_definition.json")

    user_prompt = "What is the square root of 16?"

    prompt = build_prompt(user_prompt, functions)

    print(prompt)


if __name__ == "__main__":
    main()
