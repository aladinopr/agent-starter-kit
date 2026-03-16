"""4 runnable examples for the autonomous agent."""

from agent import run_agent

EXAMPLES = {
    "1": {
        "name": "Research Task",
        "task": "Search the web for the latest news about AI agents, summarize the top 3 developments, and write the summary to a file called 'ai_news.md'.",
    },
    "2": {
        "name": "Code Task",
        "task": "Write a Python function that finds all prime numbers up to N using the Sieve of Eratosthenes. Test it with N=100 and verify the output is correct.",
    },
    "3": {
        "name": "File Analysis",
        "task": "Read the file 'agent.py' in the current directory, analyze its structure, and write a brief code review to 'review.md' covering: lines of code, main functions, and suggestions for improvement.",
    },
    "4": {
        "name": "Multi-Step Task",
        "task": "1) Search the web for Python best practices in 2025. 2) Write a Python script called 'best_practices.py' that demonstrates 5 of those practices with examples. 3) Run the script to verify it works. 4) Write a summary of what you did to 'summary.md'.",
    },
}


def main():
    print("\n╔══════════════════════════════════════╗")
    print("║     Agent Starter Kit - Examples     ║")
    print("╚══════════════════════════════════════╝\n")

    for key, example in EXAMPLES.items():
        print(f"  {key}. {example['name']}")
        print(f"     {example['task'][:70]}...")
        print()

    print("  5. Custom task (enter your own)")
    print()

    choice = input("Pick an example (1-5): ").strip()

    if choice in EXAMPLES:
        task = EXAMPLES[choice]["task"]
        print(f"\nRunning: {EXAMPLES[choice]['name']}")
    elif choice == "5":
        task = input("\nEnter your task: ").strip()
        if not task:
            print("No task entered. Exiting.")
            return
    else:
        print("Invalid choice. Exiting.")
        return

    result = run_agent(task)
    print(f"\n{'='*60}")
    print("FINAL RESULT:")
    print(f"{'='*60}")
    print(result)


if __name__ == "__main__":
    main()
