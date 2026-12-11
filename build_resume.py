import json
from pathlib import Path

# Read our resume data
data = json.loads(
    Path("resume.json").read_text(encoding="utf-8")
)

# Start building the resume
lines = [
    f"# {data['name']}",
    f"**{data['headline']}**",
    f"Location: {data['location']}",
    "",
    "## Verified Skills"
]

# Include only unlocked skills with evidence
verified = [
    skill for skill in data["skills"]
    if skill["unlocked"] and skill["evidence"].strip()
]

if verified:
    for skill in verified:
        lines.append(
            f"- {skill['name']}: {skill['evidence']}"
        )
else:
    lines.append("No verified skills yet.")

# Add projects
lines += ["", "## Projects"]

if data["projects"]:
    for project in data["projects"]:
        lines.append(f"- {project}")
else:
    lines.append("No projects completed yet.")

# Generate the output file
Path("resume.md").write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8"
)

print("Resume generated successfully!")
