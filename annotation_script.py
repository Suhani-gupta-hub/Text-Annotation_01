import json
import os

# File paths and configurations
INPUT_FILE = "dataset/text.txt"
OUTPUT_FILE = "ner_annotation.json"

# List of entity labels
ENTITY_LABELS = ["PERSON", "LOCATION", "ORGANIZATION", "MISCELLANEOUS"]

def load_sentences(file_path):
    """Function to load sentences from the text file"""
    if not os.path.exists(file_path):
        print(f"Error: {file_path} file not found! Please create the file in the correct directory first.")
        return []
    
    with open(file_path, "r", encoding="utf-8") as f:
        # Separate sentences based on full stops or newlines
        text = f.read()
        sentences = [s.strip() for s in text.split('.') if s.strip()]
    return sentences

def annotate_text():
    sentences = load_sentences(INPUT_FILE)
    if not sentences:
        return

    annotated_data = []

    print("\n--- Text Annotation Tool Started ---")
    print(f"Available Labels: {', '.join(ENTITY_LABELS)}")
    print("Input Format: [Start_Word_Index] [End_Word_Index] [Label]")
    print("Example: 0 1 PERSON  (To label 'Sundar Pichai')")
    print("Press ENTER directly to skip or move to the next sentence.\n")

    for idx, sentence in enumerate(sentences):
        print("-" * 50)
        print(f"Sentence {idx + 1} of {len(sentences)}: \"{sentence}\"")
        
        # Split the sentence into words (Tokens)
        words = sentence.split()
        
        # Display word-wise indexing for user reference
        for w_idx, word in enumerate(words):
            print(f"{w_idx}:{word}", end="  ")
        print("\n")

        current_entities = []

        while True:
            user_input = input("Enter entity details (or press Enter to skip/next): ").strip()
            
            if not user_input:
                break  # Exit loop and move to next sentence on empty enter

            try:
                # Parse the user input
                parts = user_input.split()
                if len(parts) < 3:
                    print("Invalid format! Please try again (Format: Start End Label).")
                    continue

                start_w = int(parts[0])
                end_w = int(parts[1])
                label = parts[2].upper()

                if label not in ENTITY_LABELS:
                    print(f"Invalid label! Please choose from: {ENTITY_LABELS}")
                    continue

                if start_w < 0 or end_w >= len(words) or start_w > end_w:
                    print("Invalid index range! Please select a valid index within the sentence.")
                    continue

                # Convert word indices to character-based indices
                # Find start character index
                start_char = len(" ".join(words[:start_w])) + (1 if start_w > 0 else 0)
                # Find end character index
                end_char = start_char + len(" ".join(words[start_w:end_w + 1]))

                current_entities.append([start_char, end_char, label])
                print(f"Successfully added: '{' '.join(words[start_w:end_w + 1])}' -> {label}")

            except ValueError:
                print("Please enter numeric values (0, 1, 2...) for indices.")

        annotated_data.append({
            "text": sentence,
            "entities": current_entities
        })

    # Save final data into a JSON file
    with open(OUTPUT_FILE, "w", encoding="utf-8") as out_f:
        json.dump(annotated_data, out_f, indent=4, ensure_ascii=False)
    
    print("\n" + "="*50)
    print(f"Congratulations! Your annotation is complete.")
    print(f"Data successfully saved to '{OUTPUT_FILE}' file.")
    print("="*50)

if __name__ == "__main__":
    annotate_text()