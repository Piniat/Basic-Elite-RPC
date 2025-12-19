import os
import time
import glob

def get_latest_journal(journal_folder, journal_file_path):
    attempts = 0
    try:
        updated_journal_path = glob.glob(os.path.join(journal_folder, 'Journal.*.log'))
        if not updated_journal_path:
            print("No journal files found.")
        if updated_journal_path != journal_file_path:
            journal_file_path = max(updated_journal_path, key=os.path.getctime)
        attempts = 0
        return journal_file_path
    except:
        if attempts < 5:
            print("Error reading file. Retrying")
            attempts += 1
        else:
            print("Too many errors. Aborting...")
            time.sleep(2)
            os._exit(0)