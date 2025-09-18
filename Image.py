import os
import subprocess
import time
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

def capture_notebook_cells(notebook_path, output_dir='notebook_cell_images'):
    """
    Converts a Jupyter notebook to HTML and captures each cell as a separate PNG image.

    Args:
        notebook_path (str): The path to the .ipynb notebook file.
        output_dir (str): The directory to save the output images.
    """
    if not os.path.exists(notebook_path):
        print(f"Error: Notebook file not found at '{notebook_path}'")
        return

    # --- Step 1: Create output directory ---
    os.makedirs(output_dir, exist_ok=True)
    print(f"✅ Created output directory: '{output_dir}'")

    # --- Step 2: Convert Jupyter Notebook to HTML ---
    # Using subprocess to run the nbconvert command
    print("⏳ Converting notebook to HTML...")
    try:
        subprocess.run(
            ['jupyter', 'nbconvert', '--to', 'html', notebook_path],
            check=True,
            capture_output=True, 
            text=True
        )
    except subprocess.CalledProcessError as e:
        print("Error during notebook conversion:")
        print(e.stderr)
        return
    
    html_filename = os.path.splitext(notebook_path)[0] + '.html'
    print(f"✅ Successfully converted to '{html_filename}'")
    
    # --- Step 3: Use Selenium to Screenshot each cell ---
    # Setup headless Chrome browser
    options = webdriver.ChromeOptions()
    options.add_argument('--headless') # Run without opening a browser window
    options.add_argument('--window-size=1200,800') # Set a reasonable window size
    
    # Automatically install and manage the chromedriver
    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    # Get the absolute path for the HTML file URL
    html_filepath = 'file://' + os.path.abspath(html_filename)
    driver.get(html_filepath)
    
    # Allow time for the page (and any javascript like mathjax) to render
    time.sleep(3) 

    print("📸 Taking screenshots of each cell...")
    
    # Find all cell containers. In the converted HTML, they have a class 'cell'.
    cells = driver.find_elements(By.CLASS_NAME, 'cell')
    
    if not cells:
        print("Could not find any cells in the HTML file. Was it generated correctly?")
        driver.quit()
        return

    # Loop through each cell element and take a screenshot
    for i, cell in enumerate(cells):
        image_name = f'cell_{i+1:03d}.png' # e.g., cell_001.png, cell_002.png
        image_path = os.path.join(output_dir, image_name)
        
        # Taking a screenshot of the specific element
        cell.screenshot(image_path)
        print(f"    -> Saved {image_path}")

    # --- Step 4: Clean up ---
    driver.quit()
    os.remove(html_filename) # Delete the intermediate HTML file
    print(f"✅ All {len(cells)} cells captured. Temporary HTML file removed.")


if __name__ == '__main__':
    # --- IMPORTANT: Change this to the name of your notebook file ---
    NOTEBOOK_FILE = 'ML_practicals.ipynb'
    
    capture_notebook_cells(NOTEBOOK_FILE)