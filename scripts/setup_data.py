# Project by Tarrush Saxena
import kagglehub
import os
import shutil
import time

def setup_data():
    # Setup paths
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    EYE_DATA_DIR = os.path.join(BASE_DIR, 'data', 'eye_states')
    AGE_DATA_DIR = os.path.join(BASE_DIR, 'data', 'age_samples')
    
    # Download limits
    LIMIT_MRL_PER_CLASS = 1500 
    LIMIT_UTK_TOTAL = 3000

    print("--- Setting up MRL Eye Dataset ---")
    try:
        mrl_path = kagglehub.dataset_download("akashshingha850/mrl-eye-dataset")
        print(f"Dataset cached at: {mrl_path}")
        
        # Prepare destination folders
        open_dir = os.path.join(EYE_DATA_DIR, 'Open')
        closed_dir = os.path.join(EYE_DATA_DIR, 'Closed')
        os.makedirs(open_dir, exist_ok=True)
        os.makedirs(closed_dir, exist_ok=True)
        
        count_open = 0
        count_closed = 0
        
        print(f"Copying max {LIMIT_MRL_PER_CLASS} images per class to project folder...")
        
        # Recursively find images
        for root, dirs, files in os.walk(mrl_path):
            if count_open >= LIMIT_MRL_PER_CLASS and count_closed >= LIMIT_MRL_PER_CLASS:
                print("Reached limits for both classes. Stopping MRL copy.")
                break
                
            for file in files:
                if file.lower().endswith(('.png', '.jpg', '.jpeg')):
                    src_file = os.path.join(root, file)
                    
                    if ('Open' in root or 'open' in file.lower() or '_1' in file) and count_open < LIMIT_MRL_PER_CLASS:
                        shutil.copy2(src_file, open_dir)
                        count_open += 1
                        if count_open % 100 == 0: print(f"Copied {count_open} Open eyes...", end='\r')
                        
                    elif ('Closed' in root or 'closed' in file.lower() or '_0' in file) and count_closed < LIMIT_MRL_PER_CLASS:
                        shutil.copy2(src_file, closed_dir)
                        count_closed += 1
                        if count_closed % 100 == 0: print(f"Copied {count_closed} Closed eyes...", end='\r')

        print(f"\nMRL Setup Done: {count_open} Open, {count_closed} Closed.")

    except Exception as e:
        print(f"Error handling MRL dataset: {e}")

    print("\n--- Setting up UTKFace Dataset ---")
    try:
        utk_path = kagglehub.dataset_download("jangedoo/utkface-new")
        print(f"Dataset cached at: {utk_path}")
        
        os.makedirs(AGE_DATA_DIR, exist_ok=True)
        
        count = 0
        print(f"Copying max {LIMIT_UTK_TOTAL} images to project folder...")
        
        for root, dirs, files in os.walk(utk_path):
            for file in files:
                if file.lower().endswith(('.jpg', '.png', '.chip')):
                    src_file = os.path.join(root, file)
                    shutil.copy2(src_file, AGE_DATA_DIR)
                    count += 1
                    if count % 100 == 0: print(f"Copied {count} Age samples...", end='\r')
                    
                    if count >= LIMIT_UTK_TOTAL: 
                        break
            if count >= LIMIT_UTK_TOTAL:
                break
                
        print(f"\nUTKFace Setup Done: Copied {count} images.")

    except Exception as e:
        print(f"Error handling UTKFace dataset: {e}")

if __name__ == "__main__":
    setup_data()
