"""Which kind of work is this? Start at the top, and stop at the first yes."""
QUESTIONS = [("Does an existing model already do it well?", "just use it"),
             ("Does it do it well once you give it examples or pages?", "use it with a better prompt, or RAG"),
             ("Do you need its style or format to change?", "fine-tune it"),
             ("Is there truly nothing like it?", "train your own")]
for number, (question, answer) in enumerate(QUESTIONS, 1):
    print(f"{number}. {question}\n   yes -> {answer}")
