# Snap Instagram

Two small Windows helper scripts for logging Instagram pages while you browse. Open a reel or a profile in your browser, press **Print Screen**, and the script does the rest:

1. Copies the page address from the browser's address bar.
2. Finds the account username (from the address, or with [Instaloader](https://instaloader.github.io/) when it is not in it).
3. Saves a screenshot in a folder named after today's date (`dd-mm-yyyy`).
4. Adds the address and username to a spreadsheet or a JSON file.

## Two versions

| Script | Saves to |
|---|---|
| `instaloader_reel_extractor_Excel.py` | `Instagram_URL_UserName_info.xlsx` with the columns URL and Username |
| `instaloader_reel_extractor_Json.py` | `reel_info.json` |

## Run it

```
pip install -r requirements.txt
pip install openpyxl
python instaloader_reel_extractor_Excel.py
```

`openpyxl` is only needed for the Excel version. On Windows you can double-click `instaloader_reel_extractor_Excel.bat` or `instaloader_reel_extractor_Json.bat` instead.

Keep the browser window active when you press Print Screen, because the script uses the address bar to read the page address.

## Notes

- Instaloader reads public information only. Use this responsibly and follow Instagram's terms.
- Built with Python, Instaloader, pyautogui, pynput, pyperclip and Pillow.
