import os
from src.processing.engine import generate_daily_diary

def main():
    root_dir = os.path.dirname(os.path.abspath(__file__))
    detailed_path = os.path.join(root_dir, 'samples', 'detailed_diary.xlsx')
    metadata_path = os.path.join(root_dir, 'samples', 'Papoilas.xlsx')
    output_path = os.path.join(root_dir, 'output_files', 'daily_diary_TEST.xlsx')
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    print("Testing Daily Diary Generator Engine...")
    try:
        res = generate_daily_diary(
            detailed_path=detailed_path,
            metadata_path=metadata_path,
            country="Portugal",
            group="Papoilas",
            output_path=output_path
        )
        print(f"Success! output written to: {res}")
    except Exception as e:
        print(f"Error occurred: {e}")

if __name__ == "__main__":
    main()
