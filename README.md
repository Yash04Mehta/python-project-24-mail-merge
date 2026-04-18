# Mail Merge Automation (Python)

A simple Python automation script that generates personalized letters from a template using names stored in a text file.

## How it works

* Reads names from `Input/Names/invited_names.txt`
* Loads template from `Input/Letters/starting_letter.txt`
* Replaces `[name]` placeholder with each recipient’s name
* Saves personalized letters inside `Output/ReadyToSend/`

## Concepts Used

* File handling (`with open`)
* List comprehension
* String replacement
* Loop automation
* Relative file paths

## Run the project

```bash
python main.py
```

Personalized letters will be generated automatically in the output folder.
