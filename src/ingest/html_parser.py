from bs4 import BeautifulSoup
import os

def parse_my_activity(file_path):
    """
    Parses a Google MyActivity.html file and returns a list of activities.
    Each activity is a dict with 'product', 'content', and 'timestamp'.
    """
    if not os.path.exists(file_path):
        print(f"Error: File {file_path} not found.")
        return []

    with open(file_path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'html.parser')

    activities = []
    # Google MyActivity typical classes
    cells = soup.find_all('div', class_='outer-cell')
    
    for cell in cells:
        try:
            # Product is usually in a header or p tag
            header = cell.find('p', class_='mdl-typography--title')
            product = header.get_text(strip=True) if header else "Unknown"
            
            # Content is usually in content-cell
            content_cell = cell.find('div', class_='content-cell')
            content = content_cell.get_text(separator=' ', strip=True) if content_cell else ""
            
            # Timestamp is usually at the bottom of the content-cell or in a br-separated block
            # In many versions, it's just the last part of the text in content-cell
            # Let's try to refine this if we see a specific pattern
            lines = [l.strip() for l in content.split('\n') if l.strip()]
            if lines:
                timestamp = lines[-1]
            else:
                timestamp = "Unknown"
                
            activities.append({
                'product': product,
                'content': content,
                'timestamp': timestamp,
                'source': os.path.basename(file_path)
            })
        except Exception as e:
            print(f"Skipping an entry due to error: {e}")
            
    return activities

if __name__ == "__main__":
    # Test with a local file
    import sys
    if len(sys.argv) > 1:
        test_file = sys.argv[1]
        results = parse_my_activity(test_file)
        print(f"Parsed {len(results)} entries.")
        if results:
            print("Sample entry:", results[0])
