"""Visualization functions for memory maps using Plotly."""

from typing import Tuple, List
import plotly.graph_objects as go
from memory_map import MemoryRegion, format_bytes


class MemoryMapVisualizer:
    """Creates interactive visualizations of memory maps."""
    
    # Color palette for different memory types
    TYPE_COLORS = {
        'heap': '#FF6B6B',
        'stack': '#4ECDC4',
        'code': '#45B7D1',
        'data': '#FFA07A',
        'bss': '#98D8C8',
        'rodata': '#F7DC6F',
        'unknown': '#BDC3C7'
    }
    
    @staticmethod
    def sunburst(root: MemoryRegion) -> go.Figure:
        """Create an interactive sunburst chart of the memory map."""
        labels, parents, values, colors = [], [], [], []
        
        def traverse(node: MemoryRegion, parent_name: str = ""):
            labels.append(node.name)
            parents.append(parent_name)
            values.append(node.size)
            color = MemoryMapVisualizer.TYPE_COLORS.get(
                node.type, MemoryMapVisualizer.TYPE_COLORS['unknown']
            )
            colors.append(color)
            
            for child in node.children:
                traverse(child, node.name)
        
        traverse(root)
        
        fig = go.Figure(go.Sunburst(
            labels=labels,
            parents=parents,
            values=values,
            marker=dict(colors=colors),
            hovertemplate='<b>%{label}</b><br>Size: %{customdata}<extra></extra>',
            customdata=[format_bytes(v) for v in values],
        ))
        
        fig.update_layout(
            title="Memory Map - Sunburst View",
            height=700,
            font=dict(size=11),
            margin=dict(t=80, l=0, r=0, b=0)
        )
        return fig
    
    @staticmethod
    def treemap(root: MemoryRegion) -> go.Figure:
        """Create a treemap visualization of the memory map."""
        labels, parents, values, colors = [], [], [], []
        
        def traverse(node: MemoryRegion, parent_name: str = ""):
            labels.append(node.name)
            parents.append(parent_name)
            values.append(node.size)
            color = MemoryMapVisualizer.TYPE_COLORS.get(
                node.type, MemoryMapVisualizer.TYPE_COLORS['unknown']
            )
            colors.append(color)
            
            for child in node.children:
                traverse(child, node.name)
        
        traverse(root)
        
        fig = go.Figure(go.Treemap(
            labels=labels,
            parents=parents,
            values=values,
            marker=dict(colors=colors),
            hovertemplate='<b>%{label}</b><br>Size: %{customdata}<extra></extra>',
            customdata=[format_bytes(v) for v in values],
        ))
        
        fig.update_layout(
            title="Memory Map - Treemap View",
            height=700,
            margin=dict(t=80, l=10, r=10, b=10)
        )
        return fig
    
    @staticmethod
    def statistics(root: MemoryRegion) -> dict:
        """Generate statistics about the memory map."""
        def get_type_breakdown(node: MemoryRegion) -> dict:
            breakdown = {}
            
            def traverse(n: MemoryRegion):
                if n.type not in breakdown:
                    breakdown[n.type] = 0
                breakdown[n.type] += n.size
                
                for child in n.children:
                    traverse(child)
            
            traverse(node)
            return breakdown
        
        type_breakdown = get_type_breakdown(root)
        
        return {
            'total_size': format_bytes(root.total_size()),
            'region_count': root.region_count(),
            'type_breakdown': {
                t: format_bytes(s) for t, s in type_breakdown.items()
            }
        }
