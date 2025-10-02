# PDF Mail Merge Tool

This tool generates personalized PDF badges/passes by merging data from a CSV file with a PDF template. It adds personalized names and QR codes to each badge.

## Features

- Reads participant data from CSV files
- Overlays personalized names on PDF templates using custom fonts
- Generates QR codes from participant IDs
- Merges all personalized badges into a single PDF output
- Supports multiple badge types in separate folders

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

## Installation

1. **Clone or download this repository**

2. **Install required Python packages:**

```bash
pip install pandas qrcode pypdf reportlab pillow
```

The required packages are:
- `pandas` - For reading and processing CSV data
- `qrcode` - For generating QR codes
- `pypdf` - For PDF manipulation
- `reportlab` - For creating PDF overlays
- `pillow` - Image processing library (required by qrcode)

3. **Download the Bebas Neue font (optional but recommended):**

The tool uses the Bebas Neue font for professional-looking text. Download it from [Google Fonts](https://fonts.google.com/specimen/Bebas+Neue) and place the `BebasNeue-Regular.ttf` file in the same directory as your `mail_merge.py` script.

> **Note:** If the font file is not found, the tool will automatically fall back to the default Helvetica-Bold font.

## Project Structure

```
merge/
├── mail_merge.py           # Main script
├── template.pdf            # PDF template for badges
├── data.csv               # Participant data
├── BebasNeue-Regular.ttf  # Font file (optional)
├── output/                # Generated PDFs (created automatically)
│   └── merged_output.pdf
├── TFFM_Market_Only/      # Example: Market-only badges
├── TFFM_Film_Only/        # Example: Film-only badges
└── TFFM_ALL_ACCESS/       # Example: All-access badges
```

## Usage

### Basic Usage

1. **Prepare your CSV file (`data.csv`)**

   The CSV should contain at least these columns:
   - `id` - Unique identifier (used for QR code)
   - `person_name` - Name to display on the badge
   
   Example:
   ```csv
   id,person_name,person_email
   68b8803fe2559d027497e77d,John Doe,john@example.com
   68c014b54d7466a7381b1029,Jane Smith,jane@example.com
   ```

2. **Prepare your PDF template (`template.pdf`)**

   Create or use an existing PDF template where names and QR codes will be overlaid.

3. **Run the script:**

```bash
python mail_merge.py
```

The script will:
- Read all participants from `data.csv`
- Generate personalized badges with names and QR codes
- Create an `output/` directory (if it doesn't exist)
- Save the merged PDF as `output/merged_output.pdf`

### Working with Different Badge Types

If you have multiple badge types (e.g., Market Only, Film Only, All Access), navigate to the specific folder and run the script:

```bash
cd TFFM_Market_Only
python mail_merge.py
```

## Configuration

You can customize the script by editing the configuration section in `mail_merge.py`:

```python
# --- Configuration ---
NAME_BOX_X = 33.84          # X position of name box
NAME_BOX_WIDTH = 220.32     # Width of name box
NAME_Y = 233                # Y position of name

QR_X, QR_Y = 120, 165       # QR code position
QR_SIZE = 50                # QR code size

TEMPLATE_PDF = 'template.pdf'  # Template file name
DATA_CSV = 'data.csv'          # Data file name
OUTPUT_DIR = 'output'          # Output directory
```

## Troubleshooting

### Missing Dependencies
If you get import errors, ensure all packages are installed:
```bash
pip install pandas qrcode pypdf reportlab pillow
```

### Font Not Found
If you see "BebasNeue-Regular.ttf not found" warning, the script will use Helvetica-Bold as a fallback. For best results, download the font from Google Fonts.

### File Not Found Errors
Ensure that:
- `template.pdf` exists in the same directory as the script
- `data.csv` exists in the same directory as the script
- You're running the script from the correct directory

## Output

The generated PDF will be saved as `output/merged_output.pdf` and will contain all personalized badges in a single file, with one badge per page.

## Notes

- CSV files and output folders are excluded from git (see `.gitignore`)
- Each subfolder can have its own template and data for different badge types
- The script automatically creates the output directory if it doesn't exist

