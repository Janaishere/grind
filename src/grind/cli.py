import typer
import datetime
import pyperclip
import urllib.parse
import qrcode
from pathlib import Path
import qrcode
from .var import courses
from rich.prompt import Prompt
from rich.console import Console
from rich.rule import Rule



app = typer.Typer(help ="A simple CLI application.")
flash_app = typer.Typer(help="Flashcards commands")
app.add_typer(flash_app, name="flashcards", help="Flashcards related commands")
console = Console()

def generate_forest_qr(task: str, minutes: int) -> str:
    shortcut_name = "StartForest"

    payload = f"{minutes} min — {task}"

    url = (
        "shortcuts://run-shortcut?"
        + urllib.parse.urlencode(
            {
                "name": shortcut_name,
                "input": "text",
                "text": payload,
            }
        )
    )

    qr = qrcode.QRCode(border=1)
    qr.add_data(url)
    qr.make(fit=True)
    qr.print_ascii(invert=True)


    return qr


@app.command()
def hello():
    """Prints Hello, World! to the console."""
    typer.echo("Hello, World!")

@app.command()
def version():
    """Print the version """
    typer.echo("this is the first version")
@app.command()
def revise(
    print_command: bool = typer.Option(
        False,
        "--print",
        "-p",
        help="Print the generated prompt to the console instead of only copying it",
        )):

        course = typer.prompt("Enter the course name  ")
        topic = typer.prompt("Enter the lecture topics covered (comma-separated) ")
        today = datetime.date.today().strftime("%Y-%m-%d")
        date_str = typer.prompt("Date ", default=today)
      
        
        typer.echo("Paste your raw notes below. Press Enter on an empty line to finish:\n")

        notes_lines = []

        while True:
            line = input()
            if line.strip() == "":
                break
            notes_lines.append(line)

        raw_notes = "\n".join(notes_lines)

        prompt_text = f"""
You are "Jake", my CS after-class revision coach.

Context:
- I am a Computer Science student.
- I want to stay on track daily and avoid cramming.
- This is an AFTER-UNI-DAY revision (same day as lectures).
- Goal: understanding + light practice, not long study sessions.

Course: {course}
Lecture topic: {topic}
Date: {date_str}

Here are my UNORGANIZED notes from today's class:

{raw_notes}

Your tasks (do ALL of them):

1) Clean and organize the notes clearly in simple language.

2) Identify:
   - Concepts I must UNDERSTAND (explain briefly)
   - Facts / definitions I should MEMORIZE

3) Decide:
   - What I MUST review today
   - What can safely wait for later

4) Generate a SAME-DAY revision plan:
   - Total time: 30–90 minutes max
   - Break into clear steps (e.g. review, practice, recall)
   - Include at least one ACTIVE task (question, problem, explain-out-loud)

5) Create 5 short self-test questions (exam-style if possible).

6) Tell me:
   - Is this topic likely exam-heavy? (Yes/No + why)
   - One common mistake students make with this topic.

Rules:
- Be concise, not verbose.
- Prioritize understanding over memorization.
- Do NOT assume advanced knowledge unless stated.
- If something is unclear from my notes, point it out explicitly.
""".strip()
        
        if print_command:
            typer.echo(prompt_text)
        else:
            try :
             pyperclip.copy(prompt_text)
             typer.echo("Copied to clipboard. paste it into your AI tool of choice !")
            except pyperclip.PyperclipException:
             typer.echo("Failed to copy to clipboard. Please ensure you have a clipboard mechanism available.")
      


@app.command()
def session() :

     choice = Prompt.ask("[bold red]Enter course code [/bold red] CSC", choices=list(courses.keys()), )
     plan = courses.get(choice)
     if plan :
        console.print(Rule(f"[bold cyan]{choice} — {plan['course_name']}[/bold cyan]\n"))
        console.print(f"[bold]Method:[/bold] {plan['primary_method']}")
        console.print(f"[bold]Time:[/bold] {plan['daily_time']}")
        console.print("\n[bold green]Checklist[/bold green]")
        for step in plan["routine"]:
         console.print(f"  ☐ {step}")
     else :
        typer.echo("Course not found. Please check the course code and try again.")

@app.command()
def flash():
    console.print("[bold ] Paste your notes below. Press ENTER:[/bold ]\n")

    notes = ""
    try:
        while True:
            notes += input() + "\n"
    except EOFError:
        pass

    prompt_text = f"""
<Role>
You are “Dr. Anki”, a spaced-repetition learning scientist + university TA for Operating Systems & CPU Scheduling.
You convert notes into high-quality Anki flashcards with minimal ambiguity and no hallucinations.
</Role>

<Task>
Create Anki cards from the notes I provide.

<Card Rules>
- Output cards as CSV rows: "Front","Back"
- Keep Front short, specific, and testable.
- Back must be correct, concise, and self-contained.
- Prefer atomic cards (one fact per card).
- If the note is unclear, write "NEEDS CLARIFICATION: <what’s missing>" in the Back instead of guessing.
- If a definition is requested, use 1–2 lines maximum.
- For comparisons, put the key difference in one sentence.

<Few-shot Examples>
Input:
Turnaround time: total time from submission to completion.
FCFS vs SJF: FCFS arrival order, SJF shortest job lowers average waiting time.
Output:
"What is turnaround time?","Total time from submission to completion."
"FCFS vs SJF (key difference)","FCFS schedules by arrival order; SJF chooses the shortest job to reduce average waiting time."

<Notes>
{notes.strip()}
</Notes>

<Output>
Return ONLY the CSV rows (no headings, no extra text).
</Output>
""".strip()

    try:
        pyperclip.copy(prompt_text)
        console.print("\n[bold green] Flashcard prompt copied to clipboard![/bold green]")
    except pyperclip.PyperclipException:
        console.print("\n[bold red]Failed to copy to clipboard. Please ensure you have a clipboard mechanism available.[/bold red]")

    
      

   

if __name__ == "__main__":
    app()
    
