"""Data model and parser for memory map files."""

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
import json


@dataclass
class MemoryRegion:
    """Represents a memory region in the map."""
    name: str
    address: int
    size: int
    type: str = "unknown"  # e.g., 'heap', 'stack', 'code', 'data', etc.
    children: List['MemoryRegion'] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def total_size(self) -> int:
        """Calculate total size including children."""
        return self.size + sum(child.total_size() for child in self.children)
    
    def region_count(self) -> int:
        """Count total regions including children."""
        return 1 + sum(child.region_count() for child in self.children)
    
    def find_region(self, name: str) -> Optional['MemoryRegion']:
        """Search for a region by name (BFS)."""
        if self.name == name:
            return self
        for child in self.children:
            result = child.find_region(name)
            if result:
                return result
        return None


class MemoryMapParser:
    """Parser for JSON-formatted memory maps."""
    
    @staticmethod
    def from_json(filepath: str) -> MemoryRegion:
        """Load a memory map from a JSON file."""
        with open(filepath, 'r') as f:
            data = json.load(f)
        return MemoryMapParser._parse_region(data)
    
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> MemoryRegion:
        """Parse a memory map from a dictionary."""
        return MemoryMapParser._parse_region(data)
    
    @staticmethod
    def _parse_region(data: dict) -> MemoryRegion:
        """Recursively parse a region and its children."""
        children = [
            MemoryMapParser._parse_region(child)
            for child in data.get('children', [])
        ]
        
        return MemoryRegion(
            name=data['name'],
            address=data.get('address', 0),
            size=data.get('size', 0),
            type=data.get('type', 'unknown'),
            children=children,
            metadata=data.get('metadata', {})
        )


def format_bytes(size: int) -> str:
    """Format byte size into human-readable form."""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size < 1024.0:
            return f"{size:.2f} {unit}"
        size /= 1024.0
    return f"{size:.2f} PB"
