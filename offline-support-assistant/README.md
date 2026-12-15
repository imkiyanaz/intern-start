# Offline Support Assistant

## Overview

A simple terminal-based support assistant built with Python.
It searches frequently asked questions, creates support
tickets, and tracks their status.

## Requirements

- Python 3.13.9
- Python standard library
- No external packages required

## How to Run

python main.py

On macOS, you can also use:

python3 main.py

## Available Commands

| Command | Description |
| --- | --- |
| `help <search text>` | Search the FAQ |
| `report` | Create a support ticket |
| `status <ticket id>` | View ticket details |
| `commands` | Show available commands |
| `exit` | Exit the application |

## Project Structure

- main.py: Application logic and command router.
- faq.json: FAQ data with 10 questions and answers.
- tickets.json: Persistent ticket storage.
- README.md: Project documentation.
- TESTS.md: Manual test results.

## Example 1: FAQ Search

```text
> help git commit

FAQ #1
Q: What is a Git commit?
A: A commit records a snapshot of staged changes.
```

## Example 2: Ticket Management

```text
> report
Title: Exercise loading issue
Description: The exercise page does not load.
Ticket #4 created successfully.

> status 4
ID: 4
Title: Exercise loading issue
Description: The exercise page does not load.
Status: Open
```

## How It Works

1. The application receives user input.
2. The router separates the command from its argument.
3. The appropriate tool function is selected.
4. The function processes the request and returns data.
5. The application displays the result.

The main tool functions are:

- search_faq(query)
- create_ticket(title, description)
- get_ticket(ticket_id)

Tickets are stored in JSON and remain available after
restarting the application.

## Error Handling

The application handles empty inputs, unknown commands,
invalid ticket IDs, missing files, and invalid JSON.

Invalid JSON files are not overwritten.

## Limitations

This application is rule-based. It does not understand
natural language and is not connected to an LLM.

FAQ search uses case-insensitive text matching.
All tickets remain Open. Editing, deleting, and closing
tickets are outside the current project scope.

## Learning Objectives

- Python fundamentals
- Functions and separation of responsibilities
- Lists and dictionaries
- JSON file handling
- Command routing
- Input validation
- Error handling
- Data persistence
- Git and GitHub
