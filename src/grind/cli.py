import typer
import datetime
import pyperclip
import urllib.parse
import qrcode
from pathlib import Path
import qrcode




app = typer.Typer(help ="A simple CLI application.")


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
def forest() :
    """Generate a QR code to start a Forest focus session via iOS Shortcuts."""
    task = typer.prompt("Enter the task to focus on ")
    minutes = int(typer.prompt("minutes  ", default="25"))
   
    qr_path = generate_forest_qr(task, minutes)
    typer.echo(f"🌱 Forest focus handoff \n Task : {task} \n Duration: {minutes} minutes")
    typer.echo(f"Scan the QR code with your iPhone to start Forest.{qr_path}")
    

      

    

if __name__ == "__main__":
    app()
    
