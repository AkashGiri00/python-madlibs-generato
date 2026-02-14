def play_mad_libs():
    print("\n--- 📝 Welcome to the Mad Libs Generator ---")
    
    
    story_template = "One day, a {adjective} {noun} decided to {verb} across the {place}. It was truly {emotion}!"

    
    prompts = ["adjective", "noun", "verb", "place", "emotion"]
    user_inputs = {}

    for item in prompts:
        user_inputs[item] = input(f"Enter a/an {item}: ").strip()

    
    finished_story = story_template.format(**user_inputs)

    print("\n--- Here is your story! ---")
    print(finished_story)
    print("---------------------------\n")

if __name__ == "__main__":
    play_mad_libs()