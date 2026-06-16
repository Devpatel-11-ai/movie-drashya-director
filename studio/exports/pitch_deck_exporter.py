def build_pitch_deck_outline(project):
    return [{"title":project.title,"subtitle":"AI-generated film pitch by Movie Drashya Director"},{"title":"Logline","content":project.logline or project.idea[:240]},{"title":"Created By","content":"Designed & Developed by Dev Patel"}]
