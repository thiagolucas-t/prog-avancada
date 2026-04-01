from interface.cli import get_user_input
from pipeline.input_analysis import analyze_input
from pipeline.content_generation import generate_content
from pipeline.gamification import apply_gamification
from pipeline.formatter import format_output
import json

def main():
    user_input = get_user_input()

    analyzed = analyze_input(user_input)
    content = generate_content(analyzed)
    gamified = apply_gamification(content)
    final_output = format_output(gamified)

    print("\n=== PLANO DE AULA GERADO ===\n")
    print(final_output)

    with open("data/aulas.json", "a") as f:
        json.dump({"aula": final_output}, f)
        f.write("\n")

if __name__ == "__main__":
    main()