def build_markdown(project) -> str:
    movie=getattr(project,"movie",None)
    lines=[f"# {project.title}","","Designed & Developed by Dev Patel","",f"## Idea\n{project.idea}",""]
    if movie: lines += ["## Synopsis", movie.synopsis, "", "## Treatment", movie.treatment, ""]
    lines.append("## Characters")
    for c in project.characters.all(): lines.append(f"- **{c.name}** — {c.role}: {c.arc}")
    lines.append("\n## Scenes")
    for s in project.scenes.all(): lines.append(f"### Scene {s.number}: {s.title}\n{s.description}")
    return "\n".join(lines)
