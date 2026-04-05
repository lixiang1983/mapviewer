# mapviewer

A graphical tool to visualize and analyze memory map files. Built with Python, Plotly, and Dash for interactive memory analysis.

## Features

- 📊 **Multiple Visualizations**: Sunburst and treemap views for different perspectives
- 🔍 **Search & Filter**: Find specific memory regions quickly
- 📈 **Statistics**: Total size, region count, and type breakdown analysis
- 📁 **JSON Support**: Upload custom memory map files in JSON format
- ♿ **Interactive**: Hover, click, and zoom through your memory map
- 🚀 **Fast & Responsive**: Built with Dash for smooth interactivity

## Project Structure

```
mapviewer/
├── app.py                    # Main Dash web application
├── memory_map.py             # Data model and JSON parser
├── visualizer.py             # Visualization functions
├── sample_memory_map.json    # Example memory map data
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. Clone the repository:
   ```bash
   cd mapviewer
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

Start the development server:
```bash
python app.py
```

The application will be available at `http://localhost:8050`

## Memory Map JSON Format

Your JSON file should follow this structure:

```json
{
  "name": "Process Memory",
  "address": 0,
  "size": 0,
  "type": "root",
  "metadata": { "optional": "values" },
  "children": [
    {
      "name": "Code Segment",
      "address": 4096,
      "size": 2097152,
      "type": "code",
      "metadata": { "page_count": 512 },
      "children": []
    }
  ]
}
```

### Schema Fields

- `name` (string, required): Name of the memory region
- `address` (integer): Starting address of the region
- `size` (integer): Size in bytes
- `type` (string): Type of region (heap, stack, code, data, bss, rodata, unknown)
- `metadata` (object): Additional custom metadata
- `children` (array): Nested memory regions

### Supported Memory Types

- `code`: Executable code segment
- `data`: Initialized data segment
- `rodata`: Read-only data segment
- `bss`: Uninitialized data segment
- `heap`: Dynamic memory heap
- `stack`: Stack memory
- `unknown`: Other memory types

## Usage

1. **Upload a Memory Map**:
   - Click the "Upload Memory Map" button
   - Select a JSON file from your computer
   - Or use the included `sample_memory_map.json` to test

2. **View Different Perspectives**:
   - Select from dropdown to switch between Sunburst and Treemap views
   - Each view offers different insights into memory distribution

3. **Search for Regions**:
   - Use the search box to find specific memory regions
   - Visualization updates to show only that region and its hierarchy

4. **Analyze Statistics**:
   - View total memory size and region count
   - See breakdown by memory type
   - Color-coded visualization matches type categories

## Development

### Adding New Visualization Types

Edit `visualizer.py` to add new chart types:

```python
@staticmethod
def my_custom_view(root: MemoryRegion) -> go.Figure:
    # Implement your visualization
    return fig
```

Then add it to the view selector in `app.py`.

### Customizing Colors

Modify the `TYPE_COLORS` dictionary in `visualizer.py`:

```python
TYPE_COLORS = {
    'heap': '#FF6B6B',
    # Add your custom colors here
}
```

### Extending the Data Model

Add properties to the `MemoryRegion` class in `memory_map.py` as needed.

## Technologies

- **Dash**: Interactive web framework
- **Plotly**: Visualization library
- **Bootstrap**: Responsive UI components
- **Python 3.8+**: Core language

## License

MIT

## Contributing

Feel free to submit issues and enhancement requests!

## TODO

- [ ] Import from ELF/binary files
- [ ] Export visualizations to PNG/SVG
- [ ] Memory diff comparison
- [ ] Custom color themes
- [ ] Performance metrics
- [ ] Docker deployment
