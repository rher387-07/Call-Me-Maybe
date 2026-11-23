[ 1.2 -inf  0.8 -inf  2.7]
Initializing LLM...
Loading weights: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████████| 311/311 [00:02<00:00, 141.13it/s]
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Loading function definitions...
Building function Trie...
Building vocabulary cache...

Running 11 LLM tests...

Test 1/11

============================================================
Prompt: What is the sum of 2 and 3?

Selected function: fn_add_numbers

Generated parameters:
{
    "a": 2,
    "b": 3
}
============================================================

Test 2/11

============================================================
Prompt: What is the sum of 265 and 345?

Selected function: fn_add_numbers

Generated parameters:
{
    "a": 265,
    "b": 345
}
============================================================

Test 3/11

============================================================
Prompt: Greet shrek

Selected function: fn_greet

Generated parameters:
{
    "name": "shrek"
}
============================================================

Test 4/11

============================================================
Prompt: Greet john

Selected function: fn_greet

Generated parameters:
{
    "name": "john"
}
============================================================

Test 5/11

============================================================
Prompt: Reverse the string 'hello'

Selected function: fn_reverse_string

Generated parameters:
{
    "s": "olleh"
}
============================================================

Test 6/11

============================================================
Prompt: Reverse the string 'world'

Selected function: fn_reverse_string

Generated parameters:
{
    "s": "world"
}
============================================================

Test 7/11

============================================================
Prompt: What is the square root of 16?

Selected function: fn_get_square_root

Generated parameters:
{
    "a": 16
}
============================================================

Test 8/11

============================================================
Prompt: Calculate the square root of 144

Selected function: fn_get_square_root

Generated parameters:
{
    "a": 144
}
============================================================

Test 9/11

============================================================
Prompt: Replace all numbers in "Hello 34 I'm 233 years old" with NUMBERS

Selected function: fn_substitute_string_with_regex

Generated parameters:
{
    "source_string": "Hello 34 I'm 233 years old",
    "regex": "(\b//\b)",
    "replacement": "NUMBERS"
}
============================================================

Test 10/11

============================================================
Prompt: Replace all vowels in 'Programming is fun' with asterisks

Selected function: fn_substitute_string_with_regex

Generated parameters:
{
    "source_string": "Programming is fun",
    "regex": "([aeiouAEIOU])",
    "replacement": "*****"
}
============================================================

Test 11/11

============================================================
Prompt: Substitute the word 'cat' with 'dog' in 'The cat sat on the mat with another cat'

Selected function: fn_substitute_string_with_regex

Generated parameters:
{
    "source_string": "The cat sat on the mat with another cat",
    "regex": "cat",
    "replacement": "dog"
}
============================================================

