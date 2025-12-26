from rich.console import Console
from rich.text import Text

def main():
    console = Console()

    # Get user's name
    name = input("What's your name? ")

    # Create a colorful personalized greeting
    greeting = Text("Hello, ", style="bold blue")
    greeting.append(name, style="bold magenta underline")
    greeting.append("!", style="bold blue")

    console.print(greeting)


if __name__ == "__main__":
    main()
