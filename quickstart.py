#!/usr/bin/env python
"""
Quick start script to test the memory map viewer with sample data.
Run this to get started immediately without uploading a file.
"""

from memory_map import MemoryMapParser
from visualizer import MemoryMapVisualizer
import webbrowser
import os

# Load sample data
print("📂 Loading sample memory map...")
sample_file = os.path.join(os.path.dirname(__file__), 'sample_memory_map.json')
root = MemoryMapParser.from_json(sample_file)

print("✅ Sample data loaded!")
print(f"\n📊 Memory Map Statistics:")
stats = MemoryMapVisualizer.statistics(root)
print(f"   Total Size: {stats['total_size']}")
print(f"   Region Count: {stats['region_count']}")
print(f"\n📈 Breakdown by Type:")
for mem_type, size in stats['type_breakdown'].items():
    print(f"   {mem_type}: {size}")

print("\n🚀 Starting the Dash app...")
print("   Open your browser to http://localhost:8050")
print("   Press Ctrl+C to stop the server\n")

# Start the app
from app import app
app.run_server(debug=False, port=8050)
